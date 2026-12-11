import csv
import json
import sys
from pathlib import Path
from PySide6.QtGui import QAction, QActionGroup, QIcon
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QGridLayout,
    QLayout,
    QWidget,
    QFileDialog,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QStackedWidget,
)

from components.game_card import GameCard
from database import Database, Game
from game_form import FormularioJuego
from recursos import recursos_rc
from utils import cargar_ui, ICONOS_DIR, RUTA_ESTILOS


class GameDexApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        cargar_ui("main_window.ui", self)

        self.setWindowTitle("GameDex - Biblioteca Personal")
        self.resize(950, 650)

        # Asegura el menú lateral si existe oculto en el .ui
        for nombre_panel in ("sidebar", "sideMenu", "menuLateral", "dockWidget"):
            panel = self.findChild(QWidget, nombre_panel)
            if panel and hasattr(panel, "setVisible"):
                panel.setVisible(True)

        self.grid = self.findChild(QGridLayout, "gridTarjetas") or self.findChild(QGridLayout, "gridLayout")
        self.txt_buscar = (
            self.findChild(QLineEdit, "buscador")
            or self.findChild(QLineEdit, "txtBuscar")
            or self.findChild(QLineEdit, "searchEdit")
        )
        self.combo_plataforma = self.findChild(QComboBox, "filtroPlataforma")
        self.combo_genero = self.findChild(QComboBox, "filtroGenero")
        self.btn_limpiar = self.findChild(QPushButton, "limpiar")
        self.contador_juegos = self.findChild(QLabel, "cjuegos")
        self.list_filtros = self.findChild(QListWidget, "listWidget") or self.findChild(QListWidget, "menuList")

        for nombre_btn in ("anadir", "btnNuevo", "btnAgregar", "addButton", "newButton"):
            btn = self.findChild(QPushButton, nombre_btn)
            if btn:
                btn.clicked.connect(self.añadir_juego)

        if self.btn_limpiar:
            self.btn_limpiar.clicked.connect(self._limpiar_filtros)

        if self.txt_buscar:
            self.txt_buscar.textChanged.connect(self.refrescar_catalogo)

        if self.combo_plataforma:
            self.combo_plataforma.currentTextChanged.connect(self.refrescar_catalogo)

        if self.combo_genero:
            self.combo_genero.currentTextChanged.connect(self.refrescar_catalogo)

        if self.list_filtros:
            self.list_filtros.currentTextChanged.connect(self.refrescar_catalogo)

        self._poblar_filtros()
        self.refrescar_catalogo()
        self._configurar_menu()
        self._configurar_navegacion()
        self._cambiar_pagina(0)
        self._actualizar_estadisticas()

    def closeEvent(self, event):
        self.db.cerrar_base()
        super().closeEvent(event)

    def _poblar_filtros(self):
        if self.combo_plataforma:
            actual = self.combo_plataforma.currentText()
            self.combo_plataforma.blockSignals(True)
            self.combo_plataforma.clear()
            self.combo_plataforma.addItem("Todas")
            for plat in self.db.valores_distintos("plataforma"):
                if plat:
                    self.combo_plataforma.addItem(plat)
            if actual:
                idx = self.combo_plataforma.findText(actual)
                if idx >= 0:
                    self.combo_plataforma.setCurrentIndex(idx)
            self.combo_plataforma.blockSignals(False)

        if self.combo_genero:
            actual = self.combo_genero.currentText()
            self.combo_genero.blockSignals(True)
            self.combo_genero.clear()
            self.combo_genero.addItem("Todos")
            for gen in self.db.valores_distintos("genero"):
                if gen:
                    self.combo_genero.addItem(gen)
            if actual:
                idx = self.combo_genero.findText(actual)
                if idx >= 0:
                    self.combo_genero.setCurrentIndex(idx)
            self.combo_genero.blockSignals(False)

    def _limpiar_filtros(self):
        if self.txt_buscar:
            self.txt_buscar.clear()
        if self.combo_plataforma:
            self.combo_plataforma.setCurrentIndex(0)
        if self.combo_genero:
            self.combo_genero.setCurrentIndex(0)
        self.refrescar_catalogo()

    def limpiar_grid(self):
        if not self.grid:
            return
        while self.grid.count():
            item = self.grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def _configurar_menu(self):
        iconos = {
            "nuevo": ICONOS_DIR / "aniadir.png",
            "csv": ICONOS_DIR / "csv.png",
            "json": ICONOS_DIR / "json.png",
            "claro": ICONOS_DIR / "claro.png",
            "oscuro": ICONOS_DIR / "oscuro.png",
            "salir": ICONOS_DIR / "salir.png",
        }
        grupo_temas = QActionGroup(self)
        grupo_temas.setExclusive(True)

        for accion in self.findChildren(QAction):
            nombre = (accion.objectName() or "").lower()
            texto = (accion.text() or "").lower()

            if "nuevo" in nombre or "nuevo" in texto:
                if iconos["nuevo"].exists():
                    accion.setIcon(QIcon(str(iconos["nuevo"])))
                accion.triggered.connect(self.añadir_juego)
            elif "csv" in nombre or "csv" in texto:
                if iconos["csv"].exists():
                    accion.setIcon(QIcon(str(iconos["csv"])))
                accion.triggered.connect(self._exportar_csv)
            elif "json" in nombre or "json" in texto:
                if iconos["json"].exists():
                    accion.setIcon(QIcon(str(iconos["json"])))
                accion.triggered.connect(self._exportar_json)
            elif "claro" in nombre or "claro" in texto:
                if iconos["claro"].exists():
                    accion.setIcon(QIcon(str(iconos["claro"])))
                accion.setCheckable(True)
                grupo_temas.addAction(accion)
                accion.triggered.connect(lambda _=False: self._aplicar_tema("claro.qss"))
            elif "oscuro" in nombre or "oscuro" in texto:
                if iconos["oscuro"].exists():
                    accion.setIcon(QIcon(str(iconos["oscuro"])))
                accion.setCheckable(True)
                grupo_temas.addAction(accion)
                accion.triggered.connect(lambda _=False: self._aplicar_tema("oscuro.qss"))
            elif "acerca" in nombre or "acerca" in texto:
                accion.triggered.connect(self._mostrar_acerca_de)
            elif "salir" in nombre or "salir" in texto:
                if iconos["salir"].exists():
                    accion.setIcon(QIcon(str(iconos["salir"])))
                accion.triggered.connect(self.close)

    def _exportar_csv(self):
        ruta_defecto = str(Path(__file__).resolve().parent / "juegos.csv")
        ruta, _ = QFileDialog.getSaveFileName(self, "Exportar a CSV", ruta_defecto, "CSV (*.csv)")
        if not ruta:
            return
        juegos = self.db.listar()
        with open(ruta, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "titulo", "genero", "plataforma", "anio", "puntuacion", "caratula"])
            for g in juegos:
                writer.writerow([g.id, g.titulo, g.genero, g.plataforma, g.anio, g.puntuacion, g.caratula])
        QMessageBox.information(self, "Exportar a CSV", f"Archivo guardado en:\n{ruta}")

    def _exportar_json(self):
        ruta_defecto = str(Path(__file__).resolve().parent / "juegos.json")
        ruta, _ = QFileDialog.getSaveFileName(self, "Exportar a JSON", ruta_defecto, "JSON (*.json)")
        if not ruta:
            return
        juegos = self.db.listar()
        datos = [
            {
                "id": g.id,
                "titulo": g.titulo,
                "genero": g.genero,
                "plataforma": g.plataforma,
                "anio": g.anio,
                "puntuacion": g.puntuacion,
                "caratula": g.caratula,
            }
            for g in juegos
        ]
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        QMessageBox.information(self, "Exportar a JSON", f"Archivo guardado en:\n{ruta}")

    def _aplicar_tema(self, nombre_qss: str):
        ruta_qss = RUTA_ESTILOS / nombre_qss
        if ruta_qss.exists():
            self.setStyleSheet(ruta_qss.read_text(encoding="utf-8"))

    def _mostrar_acerca_de(self):
        QMessageBox.information(
            self,
            "Acerca de GameDex",
            "GameDex — Biblioteca personal de videojuegos.",
        )

    def _conectar_card(self, card, game_id):
        for nombre in ("editar_signal", "edit_requested", "editar_clicked", "on_editar"):
            senial = getattr(card, nombre, None)
            if senial is not None and hasattr(senial, "connect"):
                senial.connect(lambda _=None, gid=game_id: self.editar_juego(gid))
                break

        for nombre in ("eliminar_signal", "delete_requested", "eliminar_clicked", "on_eliminar"):
            senial = getattr(card, nombre, None)
            if senial is not None and hasattr(senial, "connect"):
                senial.connect(lambda _=None, gid=game_id: self.eliminar_juego(gid))
                break

    def refrescar_catalogo(self):
        if not self.grid:
            return
        self.limpiar_grid()

        texto = self.txt_buscar.text().strip() if self.txt_buscar else ""
        plat = self.combo_plataforma.currentText() if self.combo_plataforma else "Todas"
        gen = self.combo_genero.currentText() if self.combo_genero else "Todos"
        filtro = (
            self.list_filtros.currentItem().text()
            if (self.list_filtros and self.list_filtros.currentItem())
            else ""
        )

        juegos = self.db.listar(texto=texto)
        if plat and plat != "Todas":
            juegos = [j for j in juegos if (j.plataforma or "") == plat]
        if gen and gen != "Todos":
            juegos = [j for j in juegos if (j.genero or "") == gen]
        if filtro == "Filtrar por Categoría":
            juegos = sorted(juegos, key=lambda g: (g.genero or "").lower())
        
        # Actualizar contador de videojuegos
        if self.contador_juegos is not None:
            self.contador_juegos.setText(f"{len(juegos)} juegos")
            
        columnas = 3
        for idx, juego in enumerate(juegos):
            fila = idx // columnas
            col = idx % columnas
            card = GameCard(juego)
            self._conectar_card(card, juego.id)
            self.grid.addWidget(card, fila, col)

    def añadir_juego(self):
        dialog = FormularioJuego(
            self,
            generos=self.db.valores_distintos("genero"),
            plataformas=self.db.valores_distintos("plataforma"),
        )
        if dialog.exec():
            self.db.agregar(dialog.obtener_game())
            self._poblar_filtros()
            self.refrescar_catalogo()
            self._actualizar_estadisticas()

    def editar_juego(self, game_id):
        juego = self.db.obtener(game_id)
        if not juego:
            return
        dialog = FormularioJuego(
            self,
            game=juego,
            generos=self.db.valores_distintos("genero"),
            plataformas=self.db.valores_distintos("plataforma"),
        )
        if dialog.exec():
            self.db.actualizar(dialog.obtener_game())
            self._poblar_filtros()
            self.refrescar_catalogo()
            self._actualizar_estadisticas()

    def eliminar_juego(self, game_id):
        resp = QMessageBox.warning(
            self,
            "Confirmar eliminación",
            "¿Seguro que quieres eliminar este videojuego?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if resp == QMessageBox.StandardButton.Yes:
            self.db.eliminar(game_id)
            self._poblar_filtros()
            self.refrescar_catalogo()
            self._actualizar_estadisticas()

    def _configurar_navegacion(self):
        stacked = self.findChild(QStackedWidget, "stackedWidget")
        sidebar = self.findChild(QListWidget, "sidebar")

        if sidebar and stacked:
            sidebar.currentRowChanged.connect(self._cambiar_pagina)

        for accion in self.findChildren(QAction):
            nombre = (accion.objectName() or "").lower()
            if "catalogo" in nombre or "catálogo" in nombre:
                accion.triggered.connect(lambda _=False: self._cambiar_pagina(0))
            elif "estadistica" in nombre or "estadística" in nombre:
                accion.triggered.connect(lambda _=False: self._cambiar_pagina(1))

        self._actualizar_estadisticas()

    def _cambiar_pagina(self, indice: int):
        stacked = self.findChild(QStackedWidget, "stackedWidget")
        sidebar = self.findChild(QListWidget, "sidebar")

        if stacked:
            stacked.setCurrentIndex(indice)
        if sidebar and sidebar.currentRow() != indice:
            sidebar.setCurrentRow(indice)
        if indice == 1:
            self._actualizar_estadisticas()

    def _actualizar_estadisticas(self):
        juegos = self.db.listar()
        lbl_total = self.findChild(QLabel, "startTotal")
        if lbl_total:
            lbl_total.setText(f"Total de juegos: {len(juegos)}")

        for nombre_layout, attr in (("layoutPlataforma", "plataforma"), ("layoutGenero", "genero")):
            layout = self.findChild(QLayout, nombre_layout)
            if not layout:
                continue
            while layout.count():
                item = layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()

            conteo = {}
            for j in juegos:
                clave = getattr(j, attr, None) or "Sin especificar"
                conteo[clave] = conteo.get(clave, 0) + 1

            for clave, cant in sorted(conteo.items(), key=lambda x: (-x[1], x[0])):
                layout.addWidget(QLabel(f"{clave}: {cant}"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = GameDexApp()
    ventana.show()
    sys.exit(app.exec())