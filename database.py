import sqlite3 as sql
import unicodedata
from pathlib import Path

# Ruta de la base de datos (relativa a este archivo, nunca absoluta)
RUTA_BD = Path(__file__).resolve().parent / "gamedex.db"


def normalizar(texto):
    """Minúsculas y sin acentos, para que 'accion' encuentre 'Acción'."""
    if texto is None:
        return ""
    descompuesto = unicodedata.normalize("NFKD", str(texto).casefold())
    return "".join(c for c in descompuesto if not unicodedata.combining(c))


class Game:
    def __init__(self, titulo, genero="", plataforma="", anio=None,
                 puntuacion=0, caratula=None, id=None):
        self.id = id                      # NUEVO: sin el id no se puede editar ni borrar
        self.titulo = titulo
        self.genero = genero
        self.plataforma = plataforma
        self.anio = anio
        self.puntuacion = puntuacion
        self.caratula = caratula


class Database:
    def __init__(self, ruta=RUTA_BD):
        self.conexion = sql.connect(ruta)
        self.conexion.create_function("norm", 1, normalizar)   # norm() usable dentro del SQL
        self.cursor = self.conexion.cursor()
        self.crear_base()

    def crear_base(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS videojuegos (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo      TEXT    NOT NULL CHECK(length(trim(titulo)) > 0),
                genero      TEXT,
                plataforma  TEXT,
                anio        INTEGER,
                puntuacion  INTEGER NOT NULL DEFAULT 0
                            CHECK (puntuacion BETWEEN 0 AND 5),
                caratula    TEXT
            );
        """)
        self.conexion.commit()

    def cerrar_base(self):
        self.conexion.close()

    # ------------------------------------------------------------------ #
    # Validación común (la usan agregar y actualizar)
    # ------------------------------------------------------------------ #
    def _validar(self, game):
        if not game.titulo or not game.titulo.strip():
            raise ValueError("El título del videojuego no puede estar vacío.")

        if game.anio is not None:
            try:
                game.anio = int(game.anio)
            except (ValueError, TypeError):
                raise ValueError("El año debe ser un número entero válido.")
            # Esta comprobación va FUERA del try: así su mensaje no se pierde
            if not 1950 <= game.anio <= 2100:
                raise ValueError("El año debe estar entre 1950 y 2100.")

        try:
            game.puntuacion = int(game.puntuacion)
        except (ValueError, TypeError):
            raise ValueError("La puntuación debe ser un número entero válido.")
        if not 0 <= game.puntuacion <= 5:
            raise ValueError("La puntuación debe estar entre 0 y 5.")

        game.titulo = game.titulo.strip()
        game.genero = (game.genero or "").strip()
        game.plataforma = (game.plataforma or "").strip()

    # ------------------------------------------------------------------ #
    # CRUD
    # ------------------------------------------------------------------ #
    def agregar(self, game):
        self._validar(game)
        try:
            self.cursor.execute(
                "INSERT INTO videojuegos (titulo, genero, plataforma, anio, puntuacion, caratula) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (game.titulo, game.genero, game.plataforma,
                 game.anio, game.puntuacion, game.caratula),
            )
            self.conexion.commit()
        except sql.IntegrityError as e:
            self.conexion.rollback()
            raise sql.IntegrityError(f"Error de integridad en la base de datos: {e}")
        game.id = self.cursor.lastrowid
        return game.id

    def actualizar(self, game):
        """Actualiza TODOS los campos de un juego existente (necesita game.id)."""
        if game.id is None:
            raise ValueError("No se puede actualizar un videojuego sin id.")
        self._validar(game)
        try:
            self.cursor.execute(
                "UPDATE videojuegos SET titulo=?, genero=?, plataforma=?, anio=?, "
                "puntuacion=?, caratula=? WHERE id=?",
                (game.titulo, game.genero, game.plataforma,
                 game.anio, game.puntuacion, game.caratula, game.id),
            )
            self.conexion.commit()
        except sql.IntegrityError as e:
            self.conexion.rollback()
            raise sql.IntegrityError(f"Error de integridad al actualizar: {e}")

    def eliminar(self, id_juego):
        self.cursor.execute("DELETE FROM videojuegos WHERE id = ?", (id_juego,))
        self.conexion.commit()

    # ------------------------------------------------------------------ #
    # Consultas: todas devuelven objetos Game (no tuplas sueltas)
    # ------------------------------------------------------------------ #
    @staticmethod
    def _fila_a_game(fila):
        return Game(id=fila[0], titulo=fila[1], genero=fila[2], plataforma=fila[3],
                    anio=fila[4], puntuacion=fila[5], caratula=fila[6])

    def listar(self, texto="", plataforma=None, genero=None):
        """Lista juegos; la búsqueda por título y los filtros son opcionales."""
        consulta = "SELECT * FROM videojuegos WHERE 1=1"
        valores = []
        texto = normalizar(texto.strip())
        if texto:
            consulta += " AND norm(titulo) LIKE ?"
            valores.append(f"%{texto}%")
        if plataforma:
            consulta += " AND plataforma = ?"
            valores.append(plataforma)
        if genero:
            consulta += " AND genero = ?"
            valores.append(genero)
        consulta += " ORDER BY titulo COLLATE NOCASE"
        self.cursor.execute(consulta, valores)
        return [self._fila_a_game(f) for f in self.cursor.fetchall()]

    def obtener(self, id_juego):
        self.cursor.execute("SELECT * FROM videojuegos WHERE id = ?", (id_juego,))
        fila = self.cursor.fetchone()
        return self._fila_a_game(fila) if fila else None

    def valores_distintos(self, columna):
        """Plataformas o géneros distintos (para rellenar los combos de filtro)."""
        if columna not in ("genero", "plataforma"):
            raise ValueError("Columna no permitida.")
        self.cursor.execute(
            f"SELECT DISTINCT {columna} FROM videojuegos "
            f"WHERE {columna} IS NOT NULL AND {columna} <> '' "
            f"ORDER BY {columna} COLLATE NOCASE")
        return [f[0] for f in self.cursor.fetchall()]

    def contar_por(self, columna):
        """Número de juegos por plataforma o género (para las estadísticas)."""
        if columna not in ("genero", "plataforma"):
            raise ValueError("Columna no permitida.")
        self.cursor.execute(
            f"SELECT COALESCE(NULLIF({columna}, ''), 'Sin indicar') AS nombre, COUNT(*) AS total "
            f"FROM videojuegos GROUP BY nombre ORDER BY total DESC, nombre COLLATE NOCASE")
        return [(f[0], f[1]) for f in self.cursor.fetchall()]

    def media_puntuacion(self):
        """Media de los juegos valorados (puntuación > 0), o None si no hay ninguno."""
        self.cursor.execute("SELECT AVG(puntuacion) FROM videojuegos WHERE puntuacion > 0")
        return self.cursor.fetchone()[0]

    def contar(self):
        self.cursor.execute("SELECT COUNT(*) FROM videojuegos")
        return self.cursor.fetchone()[0]