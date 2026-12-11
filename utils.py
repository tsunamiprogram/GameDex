from pathlib import Path

from PySide6.QtCore import QFile, QIODevice
from PySide6.QtUiTools import QUiLoader

# Carpeta donde está este archivo: funciona igual en cualquier equipo y desde cualquier carpeta
RUTA_BASE = Path(__file__).resolve().parent
RUTA_UI = RUTA_BASE / "ui"
RUTA_RECURSOS = RUTA_BASE / "recursos"
RUTA_ESTILOS = RUTA_RECURSOS / "styles"
RUTA_IMAGENES = RUTA_RECURSOS / "imagenes"
ICONOS_DIR = RUTA_RECURSOS / "iconos"

# Registra los iconos compilados si existe recursos_rc.py en recursos/
try:
    import recursos.recursos_rc  # noqa: F401
except ImportError:
    pass


class _Cargador(QUiLoader):
    """Dibuja el .ui DENTRO de una ventana o widget que ya existe."""

    def __init__(self, ventana_base):
        super().__init__()
        self._base = ventana_base

    def createWidget(self, nombre_clase, parent=None, nombre=""):
        if parent is None:
            return self._base
        return super().createWidget(nombre_clase, parent, nombre)


def cargar_ui(nombre_archivo, ventana_base):
    ruta = RUTA_UI / nombre_archivo
    archivo = QFile(str(ruta))
    if not archivo.open(QIODevice.OpenModeFlag.ReadOnly):
        raise FileNotFoundError(f"No se pudo abrir el archivo UI: {ruta}")
    try:
        cargador = _Cargador(ventana_base)
        cargador.load(archivo)
    finally:
        archivo.close()