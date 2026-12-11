# GameDex — Biblioteca personal de videojuegos

Aplicación de escritorio desarrollada en **Python 3, PySide6 (Qt 6) y SQLite 3** para gestionar, filtrar y analizar una colección personal de videojuegos, con interfaz modular y soporte para temas claro y oscuro.

El catálogo empieza vacío: cada persona crea su propia biblioteca añadiendo los juegos que quiera, con su título, género, plataforma, año, valoración de 1 a 5 estrellas y carátula personalizada. Todo se guarda en el propio equipo, sin necesidad de conexión a internet.

![Catálogo de GameDex](screenshots/catalogo.png)

## Características principales

- **Gestión CRUD completa:** alta, edición y eliminación de videojuegos con título, género, plataforma, año de lanzamiento, valoración de 1 a 5 estrellas y carátula personalizada, con validación de campos obligatorios.
- **9 géneros disponibles,** entre ellos Acción, Aventura, Terror y RPG.
- **Catálogo visual en tarjetas (`GameCard`):** rejilla dinámica de 3 columnas con área desplazable, etiquetas de plataforma y señales desacopladas para editar y eliminar.
- **Búsqueda y filtros combinados:** filtrado en tiempo real por título, plataforma y género, con botón de reinicio rápido.
- **Panel de estadísticas:** la aplicación genera automáticamente el total de juegos y el desglose por plataforma y por género, según los juegos que haya creados en el catálogo.
- **Interoperabilidad:** exportación del catálogo completo a CSV (UTF-8) y a JSON estructurado, eligiendo dónde guardar el archivo.
- **Personalización y accesibilidad:** conmutación exclusiva entre tema claro y tema oscuro (`QActionGroup` y hojas de estilo QSS), atajos de teclado (`Ctrl+N`, `Ctrl+1`, `Ctrl+2`, `Ctrl+Q`), textos de ayuda y etiquetas accesibles.

![Menú de juegos y exportación](screenshots/menu-exportar.png)

![Formulario de nuevo videojuego](screenshots/formulario.png)

![Estadísticas de la colección](screenshots/estadisticas.png)

## Tecnologías

- Python 3
- PySide6 (Qt for Python, Qt 6)
- Qt Designer (archivos `.ui` cargados con `QUiLoader`)
- SQLite 3
- CSV y JSON (biblioteca estándar de Python)
- Hojas de estilo QSS para los temas claro y oscuro

## Estructura del proyecto

```text
GameDex2/
├── main.py                  # Punto de entrada y controlador principal (GameDexApp)
├── main_window.py           # Carga la ventana principal
├── database.py              # Modelo Game y persistencia en SQLite
├── game_form.py             # Diálogo modal de creación y edición de videojuegos
├── utils.py                 # Gestión de rutas y carga dinámica de archivos .ui
├── components/
│   └── game_card.py         # Componente visual reutilizable GameCard(QFrame)
├── ui/
│   └── main_window.ui       # Diseño declarativo de la ventana principal (Qt Designer)
├── herramientas/
├── recursos/
│   ├── recursos.qrc         # Definición de recursos gráficos
│   ├── recursos_rc.py       # Recursos embebidos para carga portátil
│   └── styles/              # Hojas de estilo claro.qss y oscuro.qss
├── screenshots/             # Capturas de la aplicación para este README
├── requirements.txt
└── README.md
```

La comunicación entre las tarjetas de juego y la ventana principal se realiza con **señales y slots de Qt**: cada tarjeta emite solo el identificador del juego al pulsar Editar o Eliminar, y la ventana principal decide qué hacer. La navegación entre Catálogo y Estadísticas se sincroniza con `QStackedWidget` y la barra lateral. Esto mantiene los componentes desacoplados, reutilizables y fáciles de mantener.

## Requisitos e instalación

```bash
git clone https://github.com/tsunamiprogram/GameDex.git
cd GameDex
pip install -r requirements.txt
python main.py
```

Si trabajas con el entorno virtual del proyecto en Windows:

```powershell
.env\Scripts\activate
pip install PySide6
python main.py
```

## Qué demuestra este proyecto

- Desarrollo de interfaces de escritorio con PySide6 y Qt Designer.
- Separación entre vista, lógica y acceso a datos.
- Creación de componentes visuales reutilizables y comunicación con señales y slots.
- Persistencia local con SQLite y operaciones CRUD completas.
- Validación de formularios y gestión de imágenes de carátula.
- Búsqueda, filtrado, estadísticas automáticas y exportación de datos a CSV y JSON.
- Diseño centrado en la usabilidad: temas claro/oscuro, atajos de teclado y accesibilidad.

## Autor

**Brayan González** — Desarrollo de Interfaces (2.º DAM - Desarrollo Aplicaciones Multiplataformas ), IES Matemático Puig Adam.

GitHub: https://github.com/tsunamiprogram
