from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

from utils import RUTA_IMAGENES


class GameCard(QFrame):
    editar_signal = Signal(int)
    eliminar_signal = Signal(int)

    ANCHO = 240
    ANCHO_CARATULA = 240
    ALTO_CARATULA = 160

    def __init__(self, game, parent=None):
        super().__init__(parent)
        self.game = game

        self.setObjectName("gameCard")
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setFixedWidth(self.ANCHO)
        self.setAccessibleName(f"Tarjeta de {game.titulo}")

        self.capa = QVBoxLayout(self)
        self.capa.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.caratula = QLabel()
        self.caratula.setObjectName("cardCover")
        self.caratula.setFixedSize(
            self.ANCHO_CARATULA,
            self.ALTO_CARATULA,
        )
        self.caratula.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.caratula.setAccessibleName(f"Carátula de {game.titulo}")

        self.mostrar_caratula(game.caratula)
        self.capa.addWidget(
            self.caratula,
            alignment=Qt.AlignmentFlag.AlignHCenter,
        )

        self.titulo = QLabel(f"<b>{game.titulo}</b>")
        self.titulo.setObjectName("cardTitle")
        self.titulo.setWordWrap(True)
        self.titulo.setToolTip(game.titulo)
        self.capa.addWidget(self.titulo)

        self.plataforma = QLabel(game.plataforma or "Sin plataforma")
        self.plataforma.setObjectName("tag")
        self.capa.addWidget(
            self.plataforma,
            alignment=Qt.AlignmentFlag.AlignLeft,
        )

        detalle = game.genero or "Sin género"
        if game.anio:
            detalle += f" · {game.anio}"
        self.genero = QLabel(detalle)
        self.capa.addWidget(self.genero)

        puntos = max(0, min(5, int(game.puntuacion or 0)))
        estrellas = "★" * puntos + "☆" * (5 - puntos)
        texto_puntuacion = f"{puntos}/5" if puntos else "Sin valorar"
        self.puntuacion = QLabel(f"{estrellas}  {texto_puntuacion}")
        self.capa.addWidget(self.puntuacion)

        fila = QHBoxLayout()

        self.boton_editar = QPushButton("Editar")
        self.boton_editar.setAccessibleName(f"Editar {game.titulo}")

        self.boton_eliminar = QPushButton("Eliminar")
        self.boton_eliminar.setObjectName("dangerButton")
        self.boton_eliminar.setAccessibleName(f"Eliminar {game.titulo}")

        fila.addWidget(self.boton_editar)
        fila.addWidget(self.boton_eliminar)
        self.capa.addLayout(fila)

        self.boton_editar.clicked.connect(
            lambda: self.editar_signal.emit(self.game.id)
        )
        self.boton_eliminar.clicked.connect(
            lambda: self.eliminar_signal.emit(self.game.id)
        )

    def mostrar_caratula(self, nombre_archivo=None):
        """Carga la carátula desde RUTA_IMAGENES o muestra el placeholder."""
        pixmap = QPixmap()

        if nombre_archivo:
            pixmap = QPixmap(str(RUTA_IMAGENES / nombre_archivo))

        if pixmap.isNull():
            pixmap = QPixmap(str(RUTA_IMAGENES / "placeholder.svg"))

        if pixmap.isNull():
            self.caratula.setText("Sin carátula")
            return

        pixmap_ajustado = pixmap.scaled(
            self.ANCHO_CARATULA,
            self.ALTO_CARATULA,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        self.caratula.setText("")
        self.caratula.setPixmap(pixmap_ajustado)