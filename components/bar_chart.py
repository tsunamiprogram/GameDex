"""BarChart: gráfico de barras horizontales dibujado con Pillow (estilo retro neón).

Cada barra es una fila de "bloques" de pixel art y lleva además su valor
numérico, de modo que la información no depende solo de la longitud ni del color.

La imagen se genera con PIL y se muestra en un QLabel. Se vuelve a dibujar
cuando cambian los datos, el tema (claro/oscuro) o el ancho del widget.
"""
from __future__ import annotations

from PIL import Image, ImageDraw, ImageFilter, ImageFont
from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QLabel, QSizePolicy, QVBoxLayout, QWidget

# Colores de cada tema (coinciden con los .qss)
TEMAS_GRAFICO = {
    "oscuro": {
        "fondo": "#160a33", "texto": "#e8f9ff", "tenue": "#8a7fb0",
        "pista": "#2a1459", "borde": "#05010d", "brillo": True,
        "gradiente": ("#ff2a9d", "#00f0ff"),
    },
    "claro": {
        "fondo": "#fff7fd", "texto": "#2b1450", "tenue": "#7a6a9c",
        "pista": "#eadcf7", "borde": "#2b1450", "brillo": False,
        "gradiente": ("#e0148a", "#00a6c2"),
    },
}

_FUENTES = {
    False: ["consola.ttf", "Consolas", "LucidaConsole", "DejaVuSansMono.ttf",
            "LiberationMono-Regular.ttf", "cour.ttf"],
    True: ["consolab.ttf", "Consolas Bold", "DejaVuSansMono-Bold.ttf",
           "LiberationMono-Bold.ttf", "courbd.ttf"],
}


def _fuente(tam: int, negrita: bool = False):
    for nombre in _FUENTES[negrita]:
        try:
            return ImageFont.truetype(nombre, tam)
        except OSError:
            continue
    return ImageFont.load_default(tam)


def _mezclar(c1: str, c2: str, t: float):
    a, b = Image.new("RGB", (1, 1), c1).getpixel((0, 0)), Image.new("RGB", (1, 1), c2).getpixel((0, 0))
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _recortar(dibujo, texto: str, fuente, ancho_max: int) -> str:
    if dibujo.textlength(texto, font=fuente) <= ancho_max:
        return texto
    while texto and dibujo.textlength(texto + "…", font=fuente) > ancho_max:
        texto = texto[:-1]
    return texto + "…"


def render_grafico(data, ancho, tema="oscuro", escala=1.0, vacio="Sin datos todavía."):
    """Devuelve una imagen PIL (RGB) con el gráfico. Medidas en px lógicos × escala."""
    t = TEMAS_GRAFICO.get(tema, TEMAS_GRAFICO["oscuro"])
    s = escala
    px = lambda v: max(1, round(v * s))                       # noqa: E731
    alto_fila, margen = 30, 6
    filas = max(1, len(data))
    W, H = px(ancho), px(filas * alto_fila + margen * 2)
    img = Image.new("RGB", (W, H), t["fondo"])
    d = ImageDraw.Draw(img)
    f_txt, f_num = _fuente(px(13)), _fuente(px(14), True)

    if not data:
        d.text((px(10), H // 2), vacio, font=f_txt, fill=t["tenue"], anchor="lm")
        return img

    maximo = max(c for _, c in data) or 1
    col_nombre = min(px(150), W // 3)
    col_num = px(34)
    x0, x1 = col_nombre + px(10), W - col_num - px(6)
    bloque, hueco = px(9), px(2)
    n_bloques = max(1, (x1 - x0 + hueco) // (bloque + hueco))
    alto_barra = px(16)

    capa_brillo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    db = ImageDraw.Draw(capa_brillo)

    for i, (nombre, cuenta) in enumerate(data):
        cy = px(margen) + round((i + 0.5) * alto_fila * s)
        y0, y1 = cy - alto_barra // 2, cy + alto_barra // 2
        # nombre
        d.text((px(8), cy), _recortar(d, nombre, f_txt, col_nombre - px(8)),
               font=f_txt, fill=t["texto"], anchor="lm")
        # pista (fondo de la barra) y bloques iluminados
        d.rectangle((x0, y0, x0 + n_bloques * (bloque + hueco) - hueco, y1), fill=t["pista"])
        llenos = max(1, round(n_bloques * cuenta / maximo)) if cuenta else 0
        for b in range(n_bloques):
            bx = x0 + b * (bloque + hueco)
            if b < llenos:
                color = _mezclar(*t["gradiente"], b / max(1, n_bloques - 1))
                d.rectangle((bx, y0, bx + bloque - 1, y1), fill=color)
                d.rectangle((bx, y0, bx + bloque - 1, y0 + px(2) - 1),            # reflejo superior
                            fill=tuple(min(255, v + 70) for v in color))
                db.rectangle((bx, y0, bx + bloque - 1, y1), fill=color + (255,))
        # número
        d.text((W - px(6), cy), str(cuenta), font=f_num, fill=t["texto"], anchor="rm")

    if t["brillo"]:                                           # resplandor neón
        halo = capa_brillo.filter(ImageFilter.GaussianBlur(px(5)))
        img = Image.alpha_composite(img.convert("RGBA"), halo).convert("RGB")
        d = ImageDraw.Draw(img)
        # los bloques se vuelven a dibujar nítidos encima del halo
        img.paste(capa_brillo.convert("RGB"), mask=capa_brillo.split()[3])

    # líneas de escaneo CRT muy suaves (solo tema oscuro)
    if tema == "oscuro":
        scan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ds = ImageDraw.Draw(scan)
        for y in range(0, H, px(3)):
            ds.line([(0, y), (W, y)], fill=(0, 0, 0, 38), width=1)
        img = Image.alpha_composite(img.convert("RGBA"), scan).convert("RGB")
    return img


class BarChart(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._data: list[tuple[str, int]] = []
        self._vacio = "Sin datos todavía."
        self._tema = "oscuro"
        self._ancho_dibujado = 0
        self._label = QLabel()
        self._label.setObjectName("chartImage")
        self._label.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self._label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        capa = QVBoxLayout(self)
        capa.setContentsMargins(0, 0, 0, 0)
        capa.addWidget(self._label)
        capa.addStretch(1)

    # ------------------------------------------------------------------ #
    def clear(self) -> None:
        self._data = []
        self._dibujar()

    def set_tema(self, tema: str) -> None:
        self._tema = tema if tema in TEMAS_GRAFICO else "oscuro"
        self._dibujar()

    def set_data(self, data: list[tuple[str, int]], empty_text: str = "Sin datos todavía.") -> None:
        self._data = list(data)
        self._vacio = empty_text
        self._label.setAccessibleName(
            "Gráfico: " + ", ".join(f"{n}: {c}" for n, c in self._data) if self._data else empty_text)
        self._dibujar()

    # ------------------------------------------------------------------ #
    def _dibujar(self) -> None:
        ancho = max(240, self.width())
        escala = self.devicePixelRatioF()
        img = render_grafico(self._data, ancho, self._tema, escala, self._vacio)
        qimg = QImage(img.tobytes("raw", "RGB"), img.width, img.height,
                      img.width * 3, QImage.Format_RGB888).copy()
        pix = QPixmap.fromImage(qimg)
        pix.setDevicePixelRatio(escala)
        self._label.setPixmap(pix)
        self._label.setFixedHeight(round(img.height / escala))
        self._ancho_dibujado = self.width()

    def resizeEvent(self, event) -> None:  # noqa: N802 (API de Qt)
        super().resizeEvent(event)
        if abs(self.width() - self._ancho_dibujado) > 2:
            self._dibujar()
