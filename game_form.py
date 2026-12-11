from datetime import date
from pathlib import Path
from shutil import copy2
from uuid import uuid4

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QLabel,
    QLineEdit,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QWidget,
)

from components.star_rating import StarRating
from database import Game
from utils import RUTA_IMAGENES, cargar_ui

GENEROS_SUGERIDOS = [
    "Acción", "Aventura", "Carreras", "Deportes", "Estrategia",
    "Plataformas", "Puzzle", "RPG", "Shooter", "Simulación", "Terror",
]

PLATAFORMAS_SUGERIDAS = [
    "PC", "PlayStation 5", "PlayStation 4",
    "Xbox Series X|S", "Nintendo Switch", "Móvil",
]


class FormularioJuego(QDialog):
    def __init__(self, parent=None, game=None, generos=(), plataformas=()):
        super().__init__(parent)
        cargar_ui("game_form.ui", self)

        self.setModal(True)
        self.game = game
        self.caratula = game.caratula if game else None

        self.titulo_form = self.findChild(QLabel, "formTitle")
        self.titulo_edit = self.findChild(QLineEdit, "tituloEdit")
        self.genero_combo = self.findChild(QComboBox, "generoCombo")
        self.plataforma_combo = self.findChild(QComboBox, "plataformaCombo")
        self.anio_spin = self.findChild(QSpinBox, "anioSpin")
        self.texto_puntuacion = self.findChild(QLabel, "ratingText")
        self.error_label = self.findChild(QLabel, "errorLabel")
        self.botones = self.findChild(QDialogButtonBox, "buttonBox")

        self.vista_caratula = self.findChild(QLabel, "coverPreview")
        self.boton_elegir_caratula = self.findChild(QPushButton, "chooseCoverButton")
        self.boton_quitar_caratula = self.findChild(QPushButton, "removeCoverButton")

        if self.vista_caratula:
            self.vista_caratula.setText("Sin carátula")
            self.vista_caratula.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if self.boton_elegir_caratula:
            self.boton_elegir_caratula.clicked.connect(self.elegir_caratula)

        if self.boton_quitar_caratula:
            self.boton_quitar_caratula.clicked.connect(self.quitar_caratula)
            self.boton_quitar_caratula.setEnabled(False)

        self.estrellas = StarRating(star_size=26)
        hueco = self.findChild(QWidget, "ratingHost")
        if hueco and hueco.layout() is not None:
            hueco.layout().insertWidget(0, self.estrellas)

        puntuacion_label = self.findChild(QLabel, "puntuacionLabel")
        if puntuacion_label:
            puntuacion_label.setBuddy(self.estrellas)

        self.estrellas.valueChanged.connect(self.actualizar_texto_puntuacion)

        if self.botones:
            guardar = self.botones.button(QDialogButtonBox.StandardButton.Save)
            cancelar = self.botones.button(QDialogButtonBox.StandardButton.Cancel)
            if guardar:
                guardar.setText("Guardar")
                guardar.setObjectName("primaryButton")
                guardar.style().unpolish(guardar)
                guardar.style().polish(guardar)
            if cancelar:
                cancelar.setText("Cancelar")
            self.botones.accepted.connect(self.accept)
            self.botones.rejected.connect(self.reject)

        if self.genero_combo:
            self.genero_combo.setEditable(True)
            self.genero_combo.addItems(sorted(set(GENEROS_SUGERIDOS) | set(generos)))
            self.genero_combo.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            self.genero_combo.setCurrentIndex(-1)

        if self.plataforma_combo:
            self.plataforma_combo.setEditable(True)
            self.plataforma_combo.addItems(sorted(set(PLATAFORMAS_SUGERIDAS) | set(plataformas)))
            self.plataforma_combo.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            self.plataforma_combo.setCurrentIndex(-1)

        if self.anio_spin:
            self.anio_spin.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            self.anio_spin.setMinimum(1950)
            self.anio_spin.setMaximum(date.today().year + 2)
            self.anio_spin.setValue(date.today().year)

        if game is None:
            if self.titulo_form:
                self.titulo_form.setText("Nuevo videojuego")
        else:
            if self.titulo_form:
                self.titulo_form.setText("Editar videojuego")
            if self.titulo_edit:
                self.titulo_edit.setText(game.titulo or "")
            if self.genero_combo:
                self.genero_combo.setCurrentText(game.genero or "")
            if self.plataforma_combo:
                self.plataforma_combo.setCurrentText(game.plataforma or "")
            if self.anio_spin and game.anio:
                self.anio_spin.setValue(game.anio)
            self.estrellas.set_value(game.puntuacion or 0)
            if game.caratula:
                self.cargar_caratula(game.caratula)

        self.setWindowTitle(self.titulo_form.text() if self.titulo_form else "Videojuego")
        self.actualizar_texto_puntuacion(self.estrellas.value())

        if self.error_label:
            self.error_label.hide()
        if self.titulo_edit:
            self.titulo_edit.setFocus()

    def elegir_caratula(self):
        ruta_origen, _ = QFileDialog.getOpenFileName(
            self, "Elegir carátula", "", "Imágenes (*.png *.jpg *.jpeg *.bmp *.webp)"
        )
        if not ruta_origen:
            return
        pixmap = QPixmap(ruta_origen)
        if pixmap.isNull():
            self.mostrar_error("No se pudo cargar la imagen seleccionada.")
            return
        try:
            Path(RUTA_IMAGENES).mkdir(parents=True, exist_ok=True)
            ext = Path(ruta_origen).suffix.lower() or ".png"
            nombre = f"{uuid4().hex}{ext}"
            copy2(ruta_origen, Path(RUTA_IMAGENES) / nombre)
        except OSError as e:
            self.mostrar_error(f"No se pudo guardar la carátula: {e}")
            return
        self.caratula = nombre
        self.mostrar_caratula(pixmap)

    def cargar_caratula(self, nombre_archivo):
        pixmap = QPixmap(str(Path(RUTA_IMAGENES) / nombre_archivo))
        if pixmap.isNull():
            self.caratula = None
            if self.vista_caratula:
                self.vista_caratula.setText("No se pudo cargar")
            if self.boton_quitar_caratula:
                self.boton_quitar_caratula.setEnabled(False)
            return
        self.caratula = nombre_archivo
        self.mostrar_caratula(pixmap)

    def mostrar_caratula(self, pixmap):
        if not self.vista_caratula:
            return

        tam = self.vista_caratula.size()

        if tam.width() <= 1 or tam.height() <= 1:
            tam = QSize(140, 190)

        ajustado = pixmap.scaled(
            tam,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self.vista_caratula.setPixmap(ajustado)

        if self.boton_quitar_caratula:
            self.boton_quitar_caratula.setEnabled(True)

    def quitar_caratula(self):
        self.caratula = None
        if self.vista_caratula:
            self.vista_caratula.clear()
            self.vista_caratula.setText("Sin carátula")
        if self.boton_quitar_caratula:
            self.boton_quitar_caratula.setEnabled(False)

    def actualizar_texto_puntuacion(self, valor):
        if self.texto_puntuacion:
            self.texto_puntuacion.setText(f"{valor} de 5" if valor else "Sin valorar")

    def validar(self):
        errores = []
        if not (self.titulo_edit and self.titulo_edit.text().strip()):
            errores.append("El título es obligatorio.")
        if not (self.genero_combo and self.genero_combo.currentText().strip()):
            errores.append("Indica el género.")
        if not (self.plataforma_combo and self.plataforma_combo.currentText().strip()):
            errores.append("Indica la plataforma.")
        return errores

    def mostrar_error(self, mensaje):
        if self.error_label:
            self.error_label.setText(mensaje)
            self.error_label.show()

    def accept(self):
        errores = self.validar()
        if errores:
            self.mostrar_error("⚠ Error:\n" + "\n".join(f"• {e}" for e in errores))
            return
        super().accept()

    def obtener_game(self):
        return Game(
            titulo=self.titulo_edit.text().strip() if self.titulo_edit else "",
            genero=self.genero_combo.currentText().strip() if self.genero_combo else "",
            plataforma=self.plataforma_combo.currentText().strip() if self.plataforma_combo else "",
            anio=self.anio_spin.value() if self.anio_spin else date.today().year,
            puntuacion=self.estrellas.value(),
            caratula=self.caratula,
            id=self.game.id if self.game else None,
        )