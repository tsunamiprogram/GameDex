"""StarRating: control de valoración con estrellas (interactivo o de solo lectura).

* Se maneja con ratón (clic, vista previa al pasar el cursor) y con teclado
  (flechas, Inicio/Fin y teclas 0-5).
* Las estrellas llenas y vacías se distinguen por FORMA (relleno frente a contorno),
  no solo por color.
* Los colores se pueden cambiar desde QSS con las propiedades
  ``qproperty-filledColor``, ``qproperty-emptyColor`` y ``qproperty-focusColor``.
"""
from __future__ import annotations

import math

from PySide6.QtCore import Property, QPointF, QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QKeyEvent, QMouseEvent, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QSizePolicy, QWidget


class StarRating(QWidget):
    """Muestra y edita una puntuación de 0 a ``max_stars`` estrellas."""

    valueChanged = Signal(int)

    def __init__(
        self,
        value: int = 0,
        max_stars: int = 5,
        read_only: bool = False,
        star_size: int = 24,
        parent: QWidget | None = None,
    ):
        super().__init__(parent)
        self._max = max_stars
        self._value = 0
        self._hover = -1
        self._read_only = read_only
        self._star_size = star_size
        self._spacing = 4
        self._filled = QColor("#b45309")
        self._empty = QColor("#6b7280")
        self._focus = QColor("#1d4ed8")

        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.setAccessibleName("Puntuación")
        self.setMouseTracking(not read_only)
        self.setFocusPolicy(Qt.NoFocus if read_only else Qt.StrongFocus)
        self.set_value(value, emit=False)

    # ------------------------------------------------------------------ #
    # Propiedades personalizables desde QSS
    # ------------------------------------------------------------------ #
    def _get_filled(self) -> QColor:
        return self._filled

    def _set_filled(self, color: QColor) -> None:
        self._filled = QColor(color)
        self.update()

    def _get_empty(self) -> QColor:
        return self._empty

    def _set_empty(self, color: QColor) -> None:
        self._empty = QColor(color)
        self.update()

    def _get_focus(self) -> QColor:
        return self._focus

    def _set_focus(self, color: QColor) -> None:
        self._focus = QColor(color)
        self.update()

    filledColor = Property(QColor, _get_filled, _set_filled)
    emptyColor = Property(QColor, _get_empty, _set_empty)
    focusColor = Property(QColor, _get_focus, _set_focus)

    # ------------------------------------------------------------------ #
    # API pública
    # ------------------------------------------------------------------ #
    def value(self) -> int:
        return self._value

    def set_value(self, value: int, emit: bool = True) -> None:
        value = max(0, min(self._max, int(value)))
        changed = value != self._value
        self._value = value
        self.setAccessibleDescription(
            f"{value} de {self._max} estrellas" if value else "Sin valorar"
        )
        self.setToolTip(self.accessibleDescription())
        self.update()
        if changed and emit:
            self.valueChanged.emit(value)

    def is_read_only(self) -> bool:
        return self._read_only

    # ------------------------------------------------------------------ #
    # Tamaño
    # ------------------------------------------------------------------ #
    def sizeHint(self) -> QSize:
        width = self._max * self._star_size + (self._max - 1) * self._spacing + 8
        return QSize(width, self._star_size + 8)

    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    # ------------------------------------------------------------------ #
    # Dibujo
    # ------------------------------------------------------------------ #
    def _star_path(self, center: QPointF, outer: float) -> QPainterPath:
        inner = outer * 0.45
        path = QPainterPath()
        for i in range(10):
            radius = outer if i % 2 == 0 else inner
            angle = -math.pi / 2 + i * math.pi / 5
            point = QPointF(
                center.x() + radius * math.cos(angle),
                center.y() + radius * math.sin(angle),
            )
            if i == 0:
                path.moveTo(point)
            else:
                path.lineTo(point)
        path.closeSubpath()
        return path

    def paintEvent(self, _event) -> None:  # noqa: N802 (API de Qt)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        shown = self._hover if self._hover >= 0 else self._value
        outer = self._star_size / 2 - 1
        for i in range(self._max):
            cx = 4 + self._star_size / 2 + i * (self._star_size + self._spacing)
            cy = self.height() / 2
            path = self._star_path(QPointF(cx, cy), outer)
            if i < shown:
                painter.setPen(QPen(self._filled.darker(130), 1.2))
                painter.setBrush(self._filled)
            else:
                painter.setPen(QPen(self._empty, 1.6))
                painter.setBrush(Qt.NoBrush)
            painter.drawPath(path)

        if self.hasFocus() and not self._read_only:
            painter.setBrush(Qt.NoBrush)
            painter.setPen(QPen(self._focus, 2))
            painter.drawRoundedRect(QRectF(self.rect()).adjusted(1, 1, -1, -1), 5, 5)

    # ------------------------------------------------------------------ #
    # Ratón
    # ------------------------------------------------------------------ #
    def _star_at(self, x: float) -> int:
        step = self._star_size + self._spacing
        index = int((x - 4) // step) + 1
        return max(1, min(self._max, index))

    def mouseMoveEvent(self, event: QMouseEvent) -> None:  # noqa: N802
        if self._read_only:
            return super().mouseMoveEvent(event)
        self._hover = self._star_at(event.position().x())
        self.update()

    def leaveEvent(self, _event) -> None:  # noqa: N802
        self._hover = -1
        self.update()

    def mousePressEvent(self, event: QMouseEvent) -> None:  # noqa: N802
        if self._read_only or event.button() != Qt.LeftButton:
            return super().mousePressEvent(event)
        clicked = self._star_at(event.position().x())
        # Pulsar la estrella ya activa quita la puntuación.
        self.set_value(0 if clicked == self._value else clicked)
        self.setFocus(Qt.MouseFocusReason)

    # ------------------------------------------------------------------ #
    # Teclado
    # ------------------------------------------------------------------ #
    def keyPressEvent(self, event: QKeyEvent) -> None:  # noqa: N802
        if self._read_only:
            return super().keyPressEvent(event)
        key = event.key()
        if key in (Qt.Key_Right, Qt.Key_Up, Qt.Key_Plus):
            self.set_value(self._value + 1)
        elif key in (Qt.Key_Left, Qt.Key_Down, Qt.Key_Minus):
            self.set_value(self._value - 1)
        elif key == Qt.Key_Home:
            self.set_value(0)
        elif key == Qt.Key_End:
            self.set_value(self._max)
        elif Qt.Key_0 <= key <= Qt.Key_9 and key - Qt.Key_0 <= self._max:
            self.set_value(key - Qt.Key_0)
        else:
            return super().keyPressEvent(event)
        event.accept()
