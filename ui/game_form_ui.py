# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'game_form.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QAbstractSpinBox, QApplication, QComboBox,
    QDialog, QDialogButtonBox, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QSpinBox, QVBoxLayout, QWidget)

class Ui_GameForm(object):
    def setupUi(self, GameForm):
        if not GameForm.objectName():
            GameForm.setObjectName(u"GameForm")
        GameForm.resize(620, 470)
        self.rootLayout = QVBoxLayout(GameForm)
        self.rootLayout.setSpacing(12)
        self.rootLayout.setObjectName(u"rootLayout")
        self.rootLayout.setContentsMargins(20, 18, 20, 16)
        self.formTitle = QLabel(GameForm)
        self.formTitle.setObjectName(u"formTitle")

        self.rootLayout.addWidget(self.formTitle)

        self.hintLabel = QLabel(GameForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.rootLayout.addWidget(self.hintLabel)

        self.bodyLayout = QHBoxLayout()
        self.bodyLayout.setSpacing(20)
        self.bodyLayout.setObjectName(u"bodyLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)
        self.formLayout.setVerticalSpacing(12)
        self.tituloLabel = QLabel(GameForm)
        self.tituloLabel.setObjectName(u"tituloLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.tituloLabel)

        self.tituloEdit = QLineEdit(GameForm)
        self.tituloEdit.setObjectName(u"tituloEdit")
        self.tituloEdit.setMaxLength(120)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.tituloEdit)

        self.generoLabel = QLabel(GameForm)
        self.generoLabel.setObjectName(u"generoLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.generoLabel)

        self.generoCombo = QComboBox(GameForm)
        self.generoCombo.setObjectName(u"generoCombo")
        self.generoCombo.setEditable(True)
        self.generoCombo.setInsertPolicy(QComboBox.NoInsert)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.generoCombo)

        self.plataformaLabel = QLabel(GameForm)
        self.plataformaLabel.setObjectName(u"plataformaLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.plataformaLabel)

        self.plataformaCombo = QComboBox(GameForm)
        self.plataformaCombo.setObjectName(u"plataformaCombo")
        self.plataformaCombo.setEditable(True)
        self.plataformaCombo.setInsertPolicy(QComboBox.NoInsert)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.plataformaCombo)

        self.anioLabel = QLabel(GameForm)
        self.anioLabel.setObjectName(u"anioLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.anioLabel)

        self.anioSpin = QSpinBox(GameForm)
        self.anioSpin.setObjectName(u"anioSpin")
        self.anioSpin.setButtonSymbols(QAbstractSpinBox.UpDownArrows)
        self.anioSpin.setMinimum(1950)
        self.anioSpin.setMaximum(2100)
        self.anioSpin.setValue(2024)

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.anioSpin)

        self.puntuacionLabel = QLabel(GameForm)
        self.puntuacionLabel.setObjectName(u"puntuacionLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.puntuacionLabel)

        self.ratingHost = QWidget(GameForm)
        self.ratingHost.setObjectName(u"ratingHost")
        self.ratingLayout = QHBoxLayout(self.ratingHost)
        self.ratingLayout.setSpacing(10)
        self.ratingLayout.setObjectName(u"ratingLayout")
        self.ratingLayout.setContentsMargins(0, 0, 0, 0)
        self.ratingText = QLabel(self.ratingHost)
        self.ratingText.setObjectName(u"ratingText")

        self.ratingLayout.addWidget(self.ratingText)

        self.ratingSpacer = QSpacerItem(10, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.ratingLayout.addItem(self.ratingSpacer)


        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.ratingHost)


        self.bodyLayout.addLayout(self.formLayout)

        self.coverLayout = QVBoxLayout()
        self.coverLayout.setSpacing(8)
        self.coverLayout.setObjectName(u"coverLayout")
        self.coverPreview = QLabel(GameForm)
        self.coverPreview.setObjectName(u"coverPreview")
        self.coverPreview.setMinimumSize(QSize(150, 200))
        self.coverPreview.setMaximumSize(QSize(150, 200))
        self.coverPreview.setAlignment(Qt.AlignCenter)

        self.coverLayout.addWidget(self.coverPreview)

        self.chooseCoverButton = QPushButton(GameForm)
        self.chooseCoverButton.setObjectName(u"chooseCoverButton")

        self.coverLayout.addWidget(self.chooseCoverButton)

        self.removeCoverButton = QPushButton(GameForm)
        self.removeCoverButton.setObjectName(u"removeCoverButton")

        self.coverLayout.addWidget(self.removeCoverButton)

        self.coverSpacer = QSpacerItem(10, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.coverLayout.addItem(self.coverSpacer)


        self.bodyLayout.addLayout(self.coverLayout)


        self.rootLayout.addLayout(self.bodyLayout)

        self.errorLabel = QLabel(GameForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.rootLayout.addWidget(self.errorLabel)

        self.buttonBox = QDialogButtonBox(GameForm)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Save)

        self.rootLayout.addWidget(self.buttonBox)

#if QT_CONFIG(shortcut)
        self.tituloLabel.setBuddy(self.tituloEdit)
        self.generoLabel.setBuddy(self.generoCombo)
        self.plataformaLabel.setBuddy(self.plataformaCombo)
        self.anioLabel.setBuddy(self.anioSpin)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.tituloEdit, self.generoCombo)
        QWidget.setTabOrder(self.generoCombo, self.plataformaCombo)
        QWidget.setTabOrder(self.plataformaCombo, self.anioSpin)
        QWidget.setTabOrder(self.anioSpin, self.chooseCoverButton)
        QWidget.setTabOrder(self.chooseCoverButton, self.removeCoverButton)

        self.retranslateUi(GameForm)

        QMetaObject.connectSlotsByName(GameForm)
    # setupUi

    def retranslateUi(self, GameForm):
        GameForm.setWindowTitle(QCoreApplication.translate("GameForm", u"Videojuego", None))
        self.formTitle.setText(QCoreApplication.translate("GameForm", u"Nuevo videojuego", None))
        self.hintLabel.setText(QCoreApplication.translate("GameForm", u"Los campos marcados con * son obligatorios.", None))
        self.tituloLabel.setText(QCoreApplication.translate("GameForm", u"&T\u00edtulo *", None))
#if QT_CONFIG(accessibility)
        self.tituloEdit.setAccessibleName(QCoreApplication.translate("GameForm", u"T\u00edtulo del videojuego (obligatorio)", None))
#endif // QT_CONFIG(accessibility)
        self.tituloEdit.setPlaceholderText(QCoreApplication.translate("GameForm", u"Ej. The Legend of Zelda", None))
        self.generoLabel.setText(QCoreApplication.translate("GameForm", u"&G\u00e9nero *", None))
#if QT_CONFIG(accessibility)
        self.generoCombo.setAccessibleName(QCoreApplication.translate("GameForm", u"G\u00e9nero (obligatorio)", None))
#endif // QT_CONFIG(accessibility)
        self.plataformaLabel.setText(QCoreApplication.translate("GameForm", u"&Plataforma *", None))
#if QT_CONFIG(accessibility)
        self.plataformaCombo.setAccessibleName(QCoreApplication.translate("GameForm", u"Plataforma (obligatorio)", None))
#endif // QT_CONFIG(accessibility)
        self.anioLabel.setText(QCoreApplication.translate("GameForm", u"&A\u00f1o *", None))
#if QT_CONFIG(accessibility)
        self.anioSpin.setAccessibleName(QCoreApplication.translate("GameForm", u"A\u00f1o de lanzamiento (obligatorio)", None))
#endif // QT_CONFIG(accessibility)
        self.puntuacionLabel.setText(QCoreApplication.translate("GameForm", u"Puntuaci\u00f3n", None))
        self.ratingText.setText(QCoreApplication.translate("GameForm", u"Sin valorar", None))
#if QT_CONFIG(accessibility)
        self.coverPreview.setAccessibleName(QCoreApplication.translate("GameForm", u"Vista previa de la car\u00e1tula", None))
#endif // QT_CONFIG(accessibility)
        self.chooseCoverButton.setText(QCoreApplication.translate("GameForm", u"Elegir &car\u00e1tula\u2026", None))
        self.removeCoverButton.setText(QCoreApplication.translate("GameForm", u"&Quitar car\u00e1tula", None))
#if QT_CONFIG(accessibility)
        self.errorLabel.setAccessibleName(QCoreApplication.translate("GameForm", u"Errores del formulario", None))
#endif // QT_CONFIG(accessibility)
    # retranslateUi

