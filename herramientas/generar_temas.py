"""Genera los temas QSS «Akihabara Cyberpunk» (oscuro = noche, claro = día).

Uso:  python herramientas/generar_temas.py
También puedes editar directamente los .qss y pulsar F5 en la app.
"""
from pathlib import Path

ESTILOS = Path(__file__).resolve().parent.parent / "recursos" / "styles"

NOCHE = dict(
    nombre="Akihabara Noche (neón sobre asfalto mojado)",
    bg="#0d0221", panel="#160a33", panel2="#22104d", borde="#4b2a9a", borde_suave="#2f1a66",
    texto="#e8f9ff", tenue="#8a7fb0", acento="#00f0ff", acento_osc="#00a9b8",
    rosa="#ff2a9d", rosa_osc="#a8186a", amarillo="#ffe14d", sel="#2a1166",
    sobre_acento="#0d0221", cover="#120726", deshab_bg="#120726",
)
DIA = dict(
    nombre="Akihabara Día (tiendas de electrónica y carteles)",
    bg="#f3ebff", panel="#fff7fd", panel2="#eadcf7", borde="#8f6fd0", borde_suave="#cdb8ec",
    texto="#2b1450", tenue="#7a6a9c", acento="#0098b3", acento_osc="#006f85",
    rosa="#e0148a", rosa_osc="#a50d66", amarillo="#c98a00", sel="#e3d2fa",
    sobre_acento="#ffffff", cover="#f6efff", deshab_bg="#efe6fa",
)

PLANTILLA = r'''/* GameDex — tema __NOMBRE__ */

/* ---------- Base ---------- */
QMainWindow,
QDialog,
QWidget {
    background-color: __bg__;
    color: __texto__;
    font-family: "Consolas", "Lucida Console", "MS Gothic", "Courier New", monospace;
    font-size: 10pt;
}

QLabel {
    background: transparent;
    color: __texto__;
}

QLabel#titulo,
QLabel[class="titulo"] {
    color: __acento__;
    font-size: 22pt;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#formTitle {
    color: __acento__;
    font-size: 16pt;
    font-weight: bold;
}

QLabel#starTitle {
    color: __rosa__;
    font-size: 13pt;
    font-weight: bold;
}

QLabel#hintLabel,
QLabel#muted {
    color: __tenue__;
}

QLabel#errorLabel {
    color: __rosa__;
    font-weight: bold;
}

QLabel#cardTitle {
    color: __acento__;
    font-size: 11pt;
    font-weight: bold;
}

QLabel#tag {
    background-color: __panel2__;
    color: __rosa__;
    border: 1px solid __rosa__;
    padding: 2px 8px;
    font-weight: bold;
}

/* ---------- Campos ---------- */
QLineEdit,
QTextEdit,
QPlainTextEdit,
QSpinBox,
QDoubleSpinBox,
QDateEdit,
QComboBox {
    background-color: __panel__;
    color: __texto__;
    border: 2px solid __borde__;
    border-radius: 0px;
    padding: 6px 8px;
    selection-background-color: __acento__;
    selection-color: __sobre_acento__;
}

QLineEdit:focus,
QTextEdit:focus,
QPlainTextEdit:focus,
QSpinBox:focus,
QDoubleSpinBox:focus,
QDateEdit:focus,
QComboBox:focus {
    border: 2px solid __acento__;
}

QLineEdit:disabled,
QTextEdit:disabled,
QPlainTextEdit:disabled,
QSpinBox:disabled,
QDoubleSpinBox:disabled,
QDateEdit:disabled,
QComboBox:disabled {
    color: __tenue__;
    background-color: __deshab_bg__;
    border-color: __borde_suave__;
}

QLineEdit:!focus,
QTextEdit:!focus {
    placeholder-text-color: __tenue__;
}

QComboBox {
    padding-right: 28px;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 24px;
    border-left: 2px solid __borde__;
    background-color: __panel2__;
}

QComboBox::down-arrow {
    image: url(:/iconos/iconos/flecha.png);
    width: 12px;
    height: 12px;
}

QComboBox QAbstractItemView {
    background-color: __panel__;
    color: __texto__;
    border: 2px solid __acento__;
    selection-background-color: __sel__;
    selection-color: __acento__;
    outline: 0;
}

QSpinBox,
QDoubleSpinBox,
QDateEdit {
    padding-right: 24px;
}

QSpinBox::up-button,
QDoubleSpinBox::up-button,
QDateEdit::up-button {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 20px;
    background-color: __panel2__;
    border-left: 2px solid __borde__;
}

QSpinBox::down-button,
QDoubleSpinBox::down-button,
QDateEdit::down-button {
    subcontrol-origin: border;
    subcontrol-position: bottom right;
    width: 20px;
    background-color: __panel2__;
    border-left: 2px solid __borde__;
    border-top: 1px solid __borde__;
}

QSpinBox::up-arrow,
QDoubleSpinBox::up-arrow,
QDateEdit::up-arrow {
    image: url(:/iconos/iconos/flecha_arriba.png);
    width: 10px;
    height: 10px;
}

QSpinBox::down-arrow,
QDoubleSpinBox::down-arrow,
QDateEdit::down-arrow {
    image: url(:/iconos/iconos/flecha.png);
    width: 10px;
    height: 10px;
}

/* ---------- Botones estilo arcade ---------- */
QPushButton,
QToolButton {
    background-color: __panel__;
    color: __acento__;
    border: 2px solid __acento__;
    border-bottom: 4px solid __acento_osc__;
    border-radius: 0px;
    padding: 6px 14px;
    font-weight: bold;
}

QPushButton:hover,
QToolButton:hover {
    background-color: __sel__;
    border-color: __rosa__;
    border-bottom-color: __rosa_osc__;
    color: __rosa__;
}

QPushButton:pressed,
QToolButton:pressed {
    background-color: __acento__;
    color: __sobre_acento__;
    border-bottom-width: 2px;
    padding-top: 8px;
}

QPushButton:focus {
    border-color: __amarillo__;
}

QPushButton:disabled,
QToolButton:disabled {
    color: __tenue__;
    background-color: __deshab_bg__;
    border-color: __borde_suave__;
}

QPushButton#primaryButton {
    background-color: __rosa__;
    color: __sobre_acento__;
    border: 2px solid __rosa__;
    border-bottom: 4px solid __rosa_osc__;
}

QPushButton#primaryButton:hover {
    background-color: __acento__;
    border-color: __acento__;
    border-bottom-color: __acento_osc__;
    color: __sobre_acento__;
}

QPushButton#dangerButton {
    color: __rosa__;
    border-color: __rosa__;
    border-bottom-color: __rosa_osc__;
}

QPushButton#dangerButton:hover {
    background-color: __rosa__;
    color: __sobre_acento__;
}

/* ---------- Barra lateral ---------- */
QListWidget {
    background-color: __panel__;
    color: __texto__;
    border: 2px solid __borde__;
    border-radius: 0px;
    outline: 0;
    padding: 4px;
}

QListWidget::item {
    padding: 10px 12px;
    border-right: 4px solid transparent;
}

QListWidget::item:hover {
    background-color: __panel2__;
    color: __rosa__;
}

QListWidget::item:selected {
    background-color: __sel__;
    color: __acento__;
    border-right: 4px solid __rosa__;
    font-weight: bold;
}

/* ---------- Tarjetas de juegos ---------- */
QFrame#gameCard {
    background-color: __panel__;
    border: 2px solid __borde__;
    border-top: 3px solid __rosa__;
    border-radius: 0px;
}

QFrame#gameCard:hover {
    border-color: __acento__;
    border-top-color: __acento__;
}

QFrame#gameCard QLabel {
    background: transparent;
}

QLabel#cardCover {
    background-color: __cover__;
    border: none;
    color: __tenue__;
}

QLabel#coverPreview {
    background-color: __cover__;
    border: 2px dashed __borde__;
    border-radius: 0px;
    color: __tenue__;
}

/* ---------- Valoración con estrellas ---------- */
StarRating {
    qproperty-filledColor: __amarillo__;
    qproperty-emptyColor: __tenue__;
    qproperty-focusColor: __acento__;
}

/* ---------- Tablas y árboles ---------- */
QTableWidget,
QTableView,
QTreeWidget,
QTreeView {
    background-color: __panel__;
    alternate-background-color: __panel2__;
    color: __texto__;
    gridline-color: __borde_suave__;
    border: 2px solid __borde__;
    border-radius: 0px;
    selection-background-color: __sel__;
    selection-color: __acento__;
}

QTableWidget::item,
QTableView::item,
QTreeWidget::item,
QTreeView::item {
    padding: 6px;
}

QHeaderView::section {
    background-color: __panel2__;
    color: __acento__;
    border: none;
    border-bottom: 2px solid __rosa__;
    padding: 8px;
    font-weight: bold;
}

QTableCornerButton::section {
    background-color: __panel2__;
    border: none;
}

/* ---------- Casillas ---------- */
QCheckBox,
QRadioButton {
    color: __texto__;
    spacing: 8px;
}

QCheckBox::indicator,
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    background-color: __panel__;
    border: 2px solid __acento__;
    border-radius: 0px;
}

QRadioButton::indicator {
    border-radius: 8px;
}

QCheckBox::indicator:checked {
    background-color: __rosa__;
    border-color: __rosa__;
}

QRadioButton::indicator:checked {
    background-color: __rosa__;
    border: 4px solid __panel__;
}

/* ---------- Barras de desplazamiento ---------- */
QScrollArea {
    border: none;
}

QScrollBar:vertical {
    background-color: __bg__;
    width: 14px;
    margin: 0;
    border-left: 1px solid __borde_suave__;
}

QScrollBar::handle:vertical {
    background-color: __borde__;
    min-height: 28px;
    border: 2px solid __bg__;
    border-radius: 0px;
}

QScrollBar::handle:vertical:hover {
    background-color: __rosa__;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0;
}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical,
QScrollBar::add-page:horizontal,
QScrollBar::sub-page:horizontal {
    background: transparent;
}

QScrollBar:horizontal {
    background-color: __bg__;
    height: 14px;
    margin: 0;
    border-top: 1px solid __borde_suave__;
}

QScrollBar::handle:horizontal {
    background-color: __borde__;
    min-width: 28px;
    border: 2px solid __bg__;
    border-radius: 0px;
}

QScrollBar::handle:horizontal:hover {
    background-color: __rosa__;
}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0;
}

/* ---------- Pestañas ---------- */
QTabWidget::pane {
    background-color: __bg__;
    border: 2px solid __borde__;
}

QTabBar::tab {
    background-color: __panel__;
    color: __tenue__;
    border: 2px solid __borde__;
    padding: 8px 14px;
    margin-right: 3px;
}

QTabBar::tab:selected {
    color: __acento__;
    background-color: __sel__;
    border-bottom: 3px solid __rosa__;
}

QTabBar::tab:hover {
    color: __rosa__;
}

/* ---------- Grupos ---------- */
QGroupBox {
    background-color: __panel__;
    color: __acento__;
    border: 2px solid __borde__;
    border-left: 4px solid __rosa__;
    border-radius: 0px;
    margin-top: 14px;
    padding: 12px;
    font-weight: bold;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 6px;
    background-color: __bg__;
    color: __rosa__;
}

QGroupBox QLabel,
QGroupBox QWidget#chartImage {
    background: transparent;
}

/* ---------- Barra de estado y menús ---------- */
QStatusBar {
    background-color: __panel__;
    color: __acento__;
    border-top: 2px solid __rosa__;
}

QMenuBar {
    background-color: __panel__;
    color: __texto__;
    border-bottom: 2px solid __borde__;
}

QMenuBar::item {
    background: transparent;
    padding: 6px 12px;
}

QMenuBar::item:selected {
    background-color: __sel__;
    color: __rosa__;
}

QMenu {
    background-color: __panel__;
    color: __texto__;
    border: 2px solid __acento__;
}

QMenu::item {
    padding: 6px 28px 6px 12px;
}

QMenu::item:selected {
    background-color: __sel__;
    color: __rosa__;
}

QMenu::separator {
    height: 2px;
    background: __borde_suave__;
    margin: 4px 8px;
}

/* ---------- Diálogos ---------- */
QMessageBox,
QDialogButtonBox {
    background-color: __bg__;
}

QMessageBox QLabel {
    color: __texto__;
}

QCalendarWidget QWidget {
    background-color: __panel__;
    color: __texto__;
}

QCalendarWidget QToolButton {
    color: __acento__;
    background-color: __panel__;
    border: none;
}

QCalendarWidget QAbstractItemView {
    background-color: __panel__;
    selection-background-color: __rosa__;
    selection-color: __sobre_acento__;
}

/* ---------- Progreso y pistas ---------- */
QProgressBar {
    background-color: __panel__;
    color: __texto__;
    border: 2px solid __borde__;
    border-radius: 0px;
    text-align: center;
}

QProgressBar::chunk {
    background-color: __rosa__;
}

QToolTip {
    background-color: __panel__;
    color: __acento__;
    border: 2px solid __rosa__;
    padding: 5px;
}
'''


def construir(paleta):
    texto = PLANTILLA.replace("__NOMBRE__", paleta["nombre"])
    for clave, valor in paleta.items():
        texto = texto.replace(f"__{clave}__", valor)
    assert "__" not in texto.replace("__init__", ""), "queda algún marcador sin sustituir"
    return texto


if __name__ == "__main__":
    oscuro = construir(NOCHE)
    (ESTILOS / "oscuro.qss").write_text(oscuro, encoding="utf-8")
    (ESTILOS / "default.qss").write_text(oscuro, encoding="utf-8")
    (ESTILOS / "claro.qss").write_text(construir(DIA), encoding="utf-8")
    print("Temas generados.")
