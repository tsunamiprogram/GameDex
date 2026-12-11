# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QMainWindow, QMenu, QMenuBar,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QStackedWidget, QStatusBar, QVBoxLayout, QWidget)
import recursos_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(870, 600)
        MainWindow.setMinimumSize(QSize(760, 520))
        icon = QIcon()
        icon.addFile(u":/iconos/app.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        self.actionNuevo_Juego = QAction(MainWindow)
        self.actionNuevo_Juego.setObjectName(u"actionNuevo_Juego")
        icon1 = QIcon()
        icon1.addFile(u":/iconos/aniadir.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionNuevo_Juego.setIcon(icon1)
        self.actionExportar_CSV = QAction(MainWindow)
        self.actionExportar_CSV.setObjectName(u"actionExportar_CSV")
        icon2 = QIcon()
        icon2.addFile(u":/iconos/csv.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionExportar_CSV.setIcon(icon2)
        self.actionExportar_JSON = QAction(MainWindow)
        self.actionExportar_JSON.setObjectName(u"actionExportar_JSON")
        icon3 = QIcon()
        icon3.addFile(u":/iconos/json.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionExportar_JSON.setIcon(icon3)
        self.actionTema_Claro = QAction(MainWindow)
        self.actionTema_Claro.setObjectName(u"actionTema_Claro")
        self.actionTema_Claro.setCheckable(True)
        icon4 = QIcon()
        icon4.addFile(u":/iconos/claro.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionTema_Claro.setIcon(icon4)
        self.actionTema_Oscuro = QAction(MainWindow)
        self.actionTema_Oscuro.setObjectName(u"actionTema_Oscuro")
        self.actionTema_Oscuro.setCheckable(True)
        icon5 = QIcon()
        icon5.addFile(u":/iconos/oscuro.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionTema_Oscuro.setIcon(icon5)
        self.actionEstadisticas = QAction(MainWindow)
        self.actionEstadisticas.setObjectName(u"actionEstadisticas")
        self.actionCatalogo = QAction(MainWindow)
        self.actionCatalogo.setObjectName(u"actionCatalogo")
        self.actionAcerca_de_GameDex = QAction(MainWindow)
        self.actionAcerca_de_GameDex.setObjectName(u"actionAcerca_de_GameDex")
        self.actionSalir = QAction(MainWindow)
        self.actionSalir.setObjectName(u"actionSalir")
        icon6 = QIcon()
        icon6.addFile(u":/iconos/salir.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionSalir.setIcon(icon6)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.sidebar = QListWidget(self.centralwidget)
        QListWidgetItem(self.sidebar)
        QListWidgetItem(self.sidebar)
        self.sidebar.setObjectName(u"sidebar")
        self.sidebar.setMinimumSize(QSize(180, 0))
        self.sidebar.setMaximumSize(QSize(200, 16777215))

        self.gridLayout.addWidget(self.sidebar, 0, 1, 1, 1)

        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.paginaCatalogo = QWidget()
        self.paginaCatalogo.setObjectName(u"paginaCatalogo")
        self.verticalLayout = QVBoxLayout(self.paginaCatalogo)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.titulo = QLabel(self.paginaCatalogo)
        self.titulo.setObjectName(u"titulo")

        self.verticalLayout.addWidget(self.titulo)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.buscador = QLineEdit(self.paginaCatalogo)
        self.buscador.setObjectName(u"buscador")
        self.buscador.setClearButtonEnabled(True)

        self.horizontalLayout_2.addWidget(self.buscador)

        self.etiquetaPlataforma = QLabel(self.paginaCatalogo)
        self.etiquetaPlataforma.setObjectName(u"etiquetaPlataforma")

        self.horizontalLayout_2.addWidget(self.etiquetaPlataforma)

        self.filtroPlataforma = QComboBox(self.paginaCatalogo)
        self.filtroPlataforma.setObjectName(u"filtroPlataforma")

        self.horizontalLayout_2.addWidget(self.filtroPlataforma)

        self.etiquetaGenero = QLabel(self.paginaCatalogo)
        self.etiquetaGenero.setObjectName(u"etiquetaGenero")

        self.horizontalLayout_2.addWidget(self.etiquetaGenero)

        self.filtroGenero = QComboBox(self.paginaCatalogo)
        self.filtroGenero.setObjectName(u"filtroGenero")

        self.horizontalLayout_2.addWidget(self.filtroGenero)

        self.limpiar = QPushButton(self.paginaCatalogo)
        self.limpiar.setObjectName(u"limpiar")

        self.horizontalLayout_2.addWidget(self.limpiar)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)

        self.anadir = QPushButton(self.paginaCatalogo)
        self.anadir.setObjectName(u"anadir")
        self.anadir.setIcon(icon1)

        self.horizontalLayout_2.addWidget(self.anadir)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.cjuegos = QLabel(self.paginaCatalogo)
        self.cjuegos.setObjectName(u"cjuegos")

        self.verticalLayout.addWidget(self.cjuegos)

        self.scrollTarjetas = QScrollArea(self.paginaCatalogo)
        self.scrollTarjetas.setObjectName(u"scrollTarjetas")
        self.scrollTarjetas.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scrollTarjetas.setWidgetResizable(True)
        self.contenedorTarjetas = QWidget()
        self.contenedorTarjetas.setObjectName(u"contenedorTarjetas")
        self.contenedorTarjetas.setGeometry(QRect(0, 0, 644, 428))
        self.gridTarjetas = QGridLayout(self.contenedorTarjetas)
        self.gridTarjetas.setSpacing(16)
        self.gridTarjetas.setObjectName(u"gridTarjetas")
        self.scrollTarjetas.setWidget(self.contenedorTarjetas)

        self.verticalLayout.addWidget(self.scrollTarjetas)

        self.stackedWidget.addWidget(self.paginaCatalogo)
        self.paginaEstadisticas = QWidget()
        self.paginaEstadisticas.setObjectName(u"paginaEstadisticas")
        self.verticalLayout_2 = QVBoxLayout(self.paginaEstadisticas)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.starTitle = QLabel(self.paginaEstadisticas)
        self.starTitle.setObjectName(u"starTitle")

        self.verticalLayout_2.addWidget(self.starTitle)

        self.startTotal = QLabel(self.paginaEstadisticas)
        self.startTotal.setObjectName(u"startTotal")

        self.verticalLayout_2.addWidget(self.startTotal)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.grupoPlataforma = QGroupBox(self.paginaEstadisticas)
        self.grupoPlataforma.setObjectName(u"grupoPlataforma")
        self.layoutPlataforma = QVBoxLayout(self.grupoPlataforma)
        self.layoutPlataforma.setObjectName(u"layoutPlataforma")

        self.horizontalLayout_5.addWidget(self.grupoPlataforma)

        self.grupoGenero = QGroupBox(self.paginaEstadisticas)
        self.grupoGenero.setObjectName(u"grupoGenero")
        self.layoutGenero = QVBoxLayout(self.grupoGenero)
        self.layoutGenero.setObjectName(u"layoutGenero")

        self.horizontalLayout_5.addWidget(self.grupoGenero)


        self.verticalLayout_2.addLayout(self.horizontalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.stackedWidget.addWidget(self.paginaEstadisticas)

        self.gridLayout.addWidget(self.stackedWidget, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 870, 33))
        self.menuJuegos = QMenu(self.menubar)
        self.menuJuegos.setObjectName(u"menuJuegos")
        self.menuVer = QMenu(self.menubar)
        self.menuVer.setObjectName(u"menuVer")
        self.menuAyuda = QMenu(self.menubar)
        self.menuAyuda.setObjectName(u"menuAyuda")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
#if QT_CONFIG(shortcut)
        self.etiquetaPlataforma.setBuddy(self.filtroPlataforma)
        self.etiquetaGenero.setBuddy(self.filtroGenero)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.sidebar, self.buscador)
        QWidget.setTabOrder(self.buscador, self.filtroPlataforma)
        QWidget.setTabOrder(self.filtroPlataforma, self.filtroGenero)
        QWidget.setTabOrder(self.filtroGenero, self.limpiar)
        QWidget.setTabOrder(self.limpiar, self.anadir)
        QWidget.setTabOrder(self.anadir, self.scrollTarjetas)

        self.menubar.addAction(self.menuJuegos.menuAction())
        self.menubar.addAction(self.menuVer.menuAction())
        self.menubar.addAction(self.menuAyuda.menuAction())
        self.menuJuegos.addAction(self.actionNuevo_Juego)
        self.menuJuegos.addAction(self.actionExportar_CSV)
        self.menuJuegos.addAction(self.actionExportar_JSON)
        self.menuJuegos.addSeparator()
        self.menuJuegos.addAction(self.actionSalir)
        self.menuVer.addAction(self.actionCatalogo)
        self.menuVer.addAction(self.actionEstadisticas)
        self.menuVer.addSeparator()
        self.menuVer.addAction(self.actionTema_Claro)
        self.menuVer.addAction(self.actionTema_Oscuro)
        self.menuAyuda.addAction(self.actionAcerca_de_GameDex)

        self.retranslateUi(MainWindow)

        self.sidebar.setCurrentRow(0)
        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"GameDex \u2014 Biblioteca de videojuegos", None))
        self.actionNuevo_Juego.setText(QCoreApplication.translate("MainWindow", u"&Nuevo juego\u2026", None))
#if QT_CONFIG(shortcut)
        self.actionNuevo_Juego.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+N", None))
#endif // QT_CONFIG(shortcut)
        self.actionExportar_CSV.setText(QCoreApplication.translate("MainWindow", u"Exportar a &CSV\u2026", None))
        self.actionExportar_JSON.setText(QCoreApplication.translate("MainWindow", u"Exportar a &JSON\u2026", None))
        self.actionTema_Claro.setText(QCoreApplication.translate("MainWindow", u"Tema c&laro", None))
        self.actionTema_Oscuro.setText(QCoreApplication.translate("MainWindow", u"Tema &oscuro", None))
        self.actionEstadisticas.setText(QCoreApplication.translate("MainWindow", u"&Estad\u00edsticas", None))
#if QT_CONFIG(shortcut)
        self.actionEstadisticas.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+2", None))
#endif // QT_CONFIG(shortcut)
        self.actionCatalogo.setText(QCoreApplication.translate("MainWindow", u"&Cat\u00e1logo", None))
#if QT_CONFIG(shortcut)
        self.actionCatalogo.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+1", None))
#endif // QT_CONFIG(shortcut)
        self.actionAcerca_de_GameDex.setText(QCoreApplication.translate("MainWindow", u"&Acerca de GameDex", None))
        self.actionSalir.setText(QCoreApplication.translate("MainWindow", u"&Salir", None))
#if QT_CONFIG(shortcut)
        self.actionSalir.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Q", None))
#endif // QT_CONFIG(shortcut)

        __sortingEnabled = self.sidebar.isSortingEnabled()
        self.sidebar.setSortingEnabled(False)
        ___qlistwidgetitem = self.sidebar.item(0)
        ___qlistwidgetitem.setText(QCoreApplication.translate("MainWindow", u"Cat\u00e1logo", None))
        ___qlistwidgetitem1 = self.sidebar.item(1)
        ___qlistwidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Estad\u00edsticas", None))
        self.sidebar.setSortingEnabled(__sortingEnabled)

#if QT_CONFIG(accessibility)
        self.sidebar.setAccessibleName(QCoreApplication.translate("MainWindow", u"Navegaci\u00f3n principal", None))
#endif // QT_CONFIG(accessibility)
        self.titulo.setText(QCoreApplication.translate("MainWindow", u"Biblioteca GameDex", None))
#if QT_CONFIG(tooltip)
        self.buscador.setToolTip(QCoreApplication.translate("MainWindow", u"Escribe para filtrar los juegos por t\u00edtulo", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buscador.setAccessibleName(QCoreApplication.translate("MainWindow", u"Buscar por t\u00edtulo", None))
#endif // QT_CONFIG(accessibility)
        self.buscador.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Buscar por t\u00edtulo\u2026", None))
        self.etiquetaPlataforma.setText(QCoreApplication.translate("MainWindow", u"&Plataforma:", None))
#if QT_CONFIG(accessibility)
        self.filtroPlataforma.setAccessibleName(QCoreApplication.translate("MainWindow", u"Filtrar por plataforma", None))
#endif // QT_CONFIG(accessibility)
        self.etiquetaGenero.setText(QCoreApplication.translate("MainWindow", u"&G\u00e9nero:", None))
#if QT_CONFIG(accessibility)
        self.filtroGenero.setAccessibleName(QCoreApplication.translate("MainWindow", u"Filtrar por g\u00e9nero", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.limpiar.setToolTip(QCoreApplication.translate("MainWindow", u"Quita la b\u00fasqueda y los filtros", None))
#endif // QT_CONFIG(tooltip)
        self.limpiar.setText(QCoreApplication.translate("MainWindow", u"&Limpiar", None))
#if QT_CONFIG(tooltip)
        self.anadir.setToolTip(QCoreApplication.translate("MainWindow", u"A\u00f1ade un videojuego nuevo (Ctrl+N)", None))
#endif // QT_CONFIG(tooltip)
        self.anadir.setText(QCoreApplication.translate("MainWindow", u"+ &A\u00f1adir juego", None))
        self.cjuegos.setText(QCoreApplication.translate("MainWindow", u"0 juegos", None))
#if QT_CONFIG(accessibility)
        self.scrollTarjetas.setAccessibleName(QCoreApplication.translate("MainWindow", u"Cat\u00e1logo de videojuegos", None))
#endif // QT_CONFIG(accessibility)
        self.starTitle.setText(QCoreApplication.translate("MainWindow", u"Estad\u00edsticas", None))
        self.startTotal.setText(QCoreApplication.translate("MainWindow", u"Total de juegos: 0", None))
        self.grupoPlataforma.setTitle(QCoreApplication.translate("MainWindow", u"Juegos por plataforma", None))
        self.grupoGenero.setTitle(QCoreApplication.translate("MainWindow", u"Juegos por g\u00e9nero", None))
        self.menuJuegos.setTitle(QCoreApplication.translate("MainWindow", u"&Juegos", None))
        self.menuVer.setTitle(QCoreApplication.translate("MainWindow", u"&Ver", None))
        self.menuAyuda.setTitle(QCoreApplication.translate("MainWindow", u"A&yuda", None))
    # retranslateUi

