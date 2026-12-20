import random
import house_generator
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (QWidget, QGridLayout, QPushButton, QSpinBox, QLabel, 
                               QGroupBox, QCheckBox, QComboBox, QSlider, QColorDialog )

class HouseGenerator(QWidget):
    def __init__(self):
        super(). __init__()

        # Configuration standard de la fenêtre
        self.setWindowTitle("House Generator")
        self.setMinimumWidth(550)
        self.setMinimumHeight(700)
        self.layout = QGridLayout(self)

        # Fonctions à ajouter à la fenêtre
        self.main_structure()
        self.roof_structure()
        self.set_color()

        # Ajout du bouton de création et liaison 
        self.create_button = QPushButton("Create")
        self.layout.addWidget(self.create_button)
        self.create_button.clicked.connect(self.on_clicked)


    def main_structure(self):
        house_body = QGroupBox("Main Structure")
        house_body_layout = QGridLayout(house_body)

        self.width = QSpinBox()
        self.width.setRange(1, 500)
        self.height = QSpinBox()
        self.height.setRange(1, 500)
        self.depth = QSpinBox()
        self.depth.setRange(1, 500)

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

        self.roof_shape = QComboBox()
        self.roof_shape.addItems(["Triangle", "Flat", "Cone"])
        #self.roof_size = QSlider(Qt.Orientation.Horizontal)
        #self.roof_size.setRange(100,500)

        # Ajout à l'interface
        roof_body_layout.addWidget(QLabel("Select your desired roof shape: "), 0, 0)
        roof_body_layout.addWidget(self.roof_shape, 0, 1)
        #roof_body_layout.addWidget(QLabel("Change roof size: "), 1, 0)
        #roof_body_layout.addWidget(self.roof_size, 1, 1)

        self.layout.addWidget(roof_body)


    def set_color(self):
        structure_color = QGroupBox("House Color")
        structure_color_layout = QGridLayout(structure_color)

        self.btn_house_color = QPushButton("Choose House Color")
        self.btn_roof_color = QPushButton("Choose Roof Color")
        self.btn_random_color = QPushButton("Randomize Colors")

        self.btn_house_color.clicked.connect(self.pick_house_color)
        self.btn_roof_color.clicked.connect(self.pick_roof_color)
        self.btn_random_color.clicked.connect(self.randomize_colors)

        structure_color_layout.addWidget(QLabel("Walls color:"), 0, 0)
        structure_color_layout.addWidget(self.btn_house_color, 0, 1)
        structure_color_layout.addWidget(QLabel("Roof color:"), 1, 0)
        structure_color_layout.addWidget(self.btn_roof_color, 1, 1)
        structure_color_layout.addWidget(self.btn_random_color, 2, 0, 1, 2)

        self.layout.addWidget(structure_color)

    def pick_house_color(self):
        house_color = QColorDialog.getColor()
        
        if house_color.isValid():
            self.house_color = house_color.getRgbF()[:3]
            self.btn_house_color.setStyleSheet(f"background-color: {house_color.name()};")

    def pick_roof_color(self):
        roof_color = QColorDialog.getColor()
        
        if roof_color.isValid():
            self.roof_color = roof_color.getRgbF()[:3]
            self.btn_roof_color.setStyleSheet(f"background-color: {roof_color.name()};")

    def randomize_colors(self):
        self.house_color = (random.random(), random.random(), random.random())
        self.roof_color = (random.random(), random.random(), random.random())
        self.btn_house_color.setStyleSheet (f"background-color: rgb({int(self.house_color[0]*255)}, {int(self.house_color[1]*255)}, {int(self.house_color[2]*255)});")
        self.btn_roof_color.setStyleSheet (f"background-color: rgb({int(self.roof_color[0]*255)}, {int(self.roof_color[1]*255)}, {int(self.roof_color[2]*255)});")

    def on_clicked(self):

        # Execute la fonction dans house_generator.py
        house_generator.generate_house(self)
        