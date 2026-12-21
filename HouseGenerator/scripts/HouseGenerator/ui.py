import random
import HouseGenerator.scripts.HouseGenerator.house_generator as house_generator
import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QGridLayout, QPushButton, QSpinBox, QLabel, QMessageBox,
                               QGroupBox, QCheckBox, QComboBox, QSlider, QColorDialog)

# Always on top
def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)


class HouseGenerator(QWidget):
    def __init__(self):
        super().__init__(maya_main_window())

        # Configuration standard de la fenêtre
        self.setWindowTitle("House Generator")
        self.setWindowFlags(Qt.Window)
        self.setMinimumWidth(550)
        self.setMinimumHeight(700)
        self.layout = QGridLayout(self)

        # Fonctions à ajouter à la fenêtre
        self.main_structure()
        self.roof_structure()
        self.fenestration_structure()
        self.set_color()

        # Ajout du bouton de création et liaison 
        self.create_button = QPushButton("Create")
        self.layout.addWidget(self.create_button)
        self.create_button.clicked.connect(self.on_clicked)


    def main_structure(self):
        house_body = QGroupBox("Main Structure")
        house_body_layout = QGridLayout(house_body)

        # Configuration des éléments paramétrables
        self.width = QSpinBox()
        self.width.setRange(1, 500)
        self.height = QSpinBox()
        self.height.setRange(1, 500)
        self.depth = QSpinBox()
        self.depth.setRange(1, 500)

        # Éléments des étages additionnels si activé.
        self.add_floors = QCheckBox()
        self.floors = QSpinBox()
        self.floors.setRange(1, 100)

        # Ajout à l'interface
        house_body_layout.addWidget(QLabel("Width: "), 0, 0)
        house_body_layout.addWidget(self.width, 0, 1)
        house_body_layout.addWidget(QLabel("Height: "), 0, 2)
        house_body_layout.addWidget(self.height, 0, 3)
        house_body_layout.addWidget(QLabel("Depth: "), 0, 4)
        house_body_layout.addWidget(self.depth, 0, 5)

        house_body_layout.addWidget(QLabel("Add more floors? "), 1, 0)
        house_body_layout.addWidget(self.add_floors, 1, 1)
        house_body_layout.addWidget(QLabel("How many total floors? : "), 1, 3)
        house_body_layout.addWidget(self.floors, 1, 4)

        self.layout.addWidget(house_body)


    def roof_structure(self):
        roof_body = QGroupBox("Roof Structure")
        roof_body_layout = QGridLayout(roof_body)

        # Configuration des éléments paramétrables
        self.roof_shape = QComboBox()
        self.roof_shape.addItems(["Triangle", "Flat", "Cone"])

        # Ajout à l'interface
        roof_body_layout.addWidget(QLabel("Select your desired roof shape: "), 0, 0)
        roof_body_layout.addWidget(self.roof_shape, 0, 1)

        self.layout.addWidget(roof_body)


    def fenestration_structure(self):
        fenestration_body = QGroupBox("Fenestration Structure")
        fenestration_body_layout = QGridLayout(fenestration_body)

        # Configuration des éléments paramétrables
        self.windows = QSpinBox()

        # Ajout à l'interface
        fenestration_body_layout.addWidget(QLabel("Amount of windows per floor: "), 0, 0)
        fenestration_body_layout.addWidget(self.windows, 0, 1)

        self.layout.addWidget(fenestration_body)


    def set_color(self):
        structure_color = QGroupBox("House Color")
        structure_color_layout = QGridLayout(structure_color)

        # Configuration des bouttons des choix de couleurs
        self.btn_house_color = QPushButton("Choose House Color")
        self.btn_roof_color = QPushButton("Choose Roof Color")
        self.btn_windows_color = QPushButton("Choose Windows Color")
        self.btn_random_color = QPushButton("Randomize Colors")

        # Connection des boutons aux fonctions 
        self.btn_house_color.clicked.connect(self.pick_house_color)
        self.btn_roof_color.clicked.connect(self.pick_roof_color)
        self.btn_windows_color.clicked.connect(self.pick_windows_color)
        self.btn_random_color.clicked.connect(self.randomize_colors)

        # Ajout à l'interface
        structure_color_layout.addWidget(QLabel("Walls color:"), 0, 0)
        structure_color_layout.addWidget(self.btn_house_color, 0, 1)
        structure_color_layout.addWidget(QLabel("Roof color:"), 1, 0)
        structure_color_layout.addWidget(self.btn_roof_color, 1, 1)
        structure_color_layout.addWidget(QLabel("Windows color:"), 2, 0)
        structure_color_layout.addWidget(self.btn_windows_color, 2, 1)
        structure_color_layout.addWidget(self.btn_random_color, 3, 0, 1, 2)

        self.layout.addWidget(structure_color)


    def pick_house_color(self):
        # Ouvre le widget 
        house_color = QColorDialog.getColor()

        # Cherche la valeur de la couleur RGB choisie
        if house_color.isValid():
            self.house_color = house_color.getRgbF()[:3]
            self.btn_house_color.setStyleSheet(f"background-color: {house_color.name()};")
        else:
            QMessageBox.warning(None,"Error", "Please pick valid color ")
            

    def pick_roof_color(self):
        # Ouvre le widget 
        roof_color = QColorDialog.getColor()

        # Cherche la valeur de la couleur RGB choisie
        if roof_color.isValid():
            self.roof_color = roof_color.getRgbF()[:3]
            self.btn_roof_color.setStyleSheet(f"background-color: {roof_color.name()};")

        else:
            QMessageBox.warning(None, "Error", "Please pick valid color ")


    def pick_windows_color(self):
        # Ouvre le widget 
        windows_color = QColorDialog.getColor()

        # Cherche la valeur de la couleur RGB choisie
        if windows_color.isValid():
            self.windows_color = windows_color.getRgbF()[:3]
            self.btn_windows_color.setStyleSheet(f"background-color: {windows_color.name()};")
        else:
            QMessageBox.warning(None, "Error", "Please pick valid color ")


    def randomize_colors(self):
        # Valeur random en RBG 
        self.house_color = (random.random(), random.random(), random.random())
        self.roof_color = (random.random(), random.random(), random.random())
        self.windows_color = (random.random(), random.random(), random.random())
        # Change la couleur du bouton à celle choisie 
        self.btn_house_color.setStyleSheet (f"background-color: rgb({int(self.house_color[0]*255)}, {int(self.house_color[1]*255)}, {int(self.house_color[2]*255)});")
        self.btn_roof_color.setStyleSheet (f"background-color: rgb({int(self.roof_color[0]*255)}, {int(self.roof_color[1]*255)}, {int(self.roof_color[2]*255)});")
        self.btn_windows_color.setStyleSheet(f"background-color: rgb({int(self.windows_color[0]*255)}, {int(self.windows_color[1]*255)}, {int(self.windows_color[2]*255)});")


    def on_clicked(self):

        # Execute la fonction dans house_generator.py
        house_generator.generate_house(self)
        