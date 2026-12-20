from maya import cmds
import random
from PySide6.QtWidgets import (QMessageBox)


def generate_house(self):

    # Connection avec les valeurs entrées
    width = self.width.value()
    height = self.height.value()
    depth = self.depth.value()
    is_checked = self.add_floors.isChecked()
    nbr_floors = self.floors.value() if is_checked else 1
    nbr_windows = self.windows.value()

    house_color = getattr(self, "house_color", (0.8, 0.8, 0.8))
    roof_color = getattr(self, "roof_color", (0.5, 0.2, 0.2))
    windows_color = getattr(self, "windows_color", (0.4, 0.7, 0.9))
    
    cmds.undoInfo(openChunk=True) # CTRL Z

    # Applique les valeurs 
    try:
   
        # Fonctions à exécuter
        cube = create_body(width, height, depth)
        all_floors = [cube]
        floors = extra_floors(cube, height, is_checked, nbr_floors)

        if floors:
            all_floors.extend(floors)

        roof = generate_roof(self, height, nbr_floors, width, depth)
        windows = generate_fenestration(self, nbr_windows, height, is_checked, width, depth, nbr_floors)

        generate_colors(all_floors, house_color, shader_name="M_walls")
        if roof:
            generate_colors([roof], roof_color, shader_name="M_roof")

        if windows:
            generate_colors(windows, windows_color, shader_name="M_windows")
        
    finally:

        cmds.undoInfo(closeChunk=True) # CTRL Z        


def create_body(width, height, depth):
    cube = cmds.polyCube(width=width, height=height, depth=depth, name="houseBody")[0]
    # Déplacer le cube vers le haut
    cmds.move(0, height / 2, 0, cube)
    # Déplacer le pivot à la base du cube
    cmds.xform(cube,worldSpace=True,pivots=(0, 0, 0))
    return cube


def extra_floors(cube, height, add_floors_checked, nbr_floors):
    generated_floors = []
    if add_floors_checked:
        
        for i in range(1, nbr_floors):
            # Duplique le cube de base
            new_floors = cmds.duplicate(cube, name=f"houseFloors_{i}")[0]
        
            # Positionne l'étage au dessus du précédent.
            floors_y_offset = height * i
            cmds.move(0, floors_y_offset, 0, new_floors, relative=True)

            generated_floors.append(new_floors)
           

    elif nbr_floors > 1:
        QMessageBox.warning(None,"Error", "Add more floors unchecked, please activate to generate additionnal floors.")
        
    
    return generated_floors


def generate_roof(self, height, nbr_floors, width, depth):

    roof_type = self.roof_shape.currentText()
    house_height = height * nbr_floors

    if roof_type == "Triangle":

        triangle_roof = cmds.polyPrism( numberOfSides=3,length=2.0,sideLength=2.0, name="triangular_roof")[0]
        cmds.setAttr(f"{triangle_roof}.rotateZ", 90)

        cmds.xform(triangle_roof, pivots=(0, -0.57735, 0), worldSpace=True)
        cmds.scale(width, height * 0.5, depth, triangle_roof)

        # Positionne le toit sur le dessus de l'édifice
        cmds.move(0, house_height, 0, triangle_roof, rotatePivotRelative=True)
        
        return triangle_roof

    elif roof_type == "Flat":

        flat_roof_height = 0.5
        flat_roof = cmds.polyCube(width=width, height=flat_roof_height, depth=depth, name="flat_roof")[0]
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        cmds.xform(flat_roof, pivots=(0, -flat_roof_height/2.0, 0), objectSpace=True)
        cmds.move(0, house_height, 0, flat_roof, rotatePivotRelative=True, worldSpace=True)

        return flat_roof

    elif roof_type == "Cone":
        border = 1.5
        radius = (max(width, depth) /2 ) * border
        cone_roof_height = height
        cone_roof = cmds.polyCone(radius=radius, height=cone_roof_height, name="cone_roof")[0]

        if width != depth:
            cmds.scale((width * border) / (radius * 2.0), 1.0, (depth * border) / (radius * 2.0), cone_roof)
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        cmds.xform(cone_roof, pivots=(0, -cone_roof_height/2.0, 0), objectSpace=True)
        cmds.move(0, house_height, 0, cone_roof, rotatePivotRelative=True,  worldSpace=True)

        return cone_roof


def generate_fenestration(self, nbr_windows, height, add_floors_checked, width, depth, nbr_floors):
    windows = []

    if nbr_windows <= 0:
        return []
    
    width_space = width * 0.8
    width_slot = width_space / nbr_windows
    window_width = min(0.4, width_slot * 0.7)
    window_height = 0.40 * height
    window_depth = min(0.2, depth * 0.2)
    window_offset = 0.075 * height

    window_PosZ = depth / 2.0

    total_floors = nbr_floors if add_floors_checked else 1

    for f in range(total_floors):
        for w in range(nbr_windows):
            window = cmds.polyCube(width=window_width, height=window_height, depth=window_depth, name=f"window_{f}_{w}")[0]
            posX = -width_space / 2.0 + width_slot * (w + 0.5)
            posY = (f + 0.5) * height
            cmds.move(posX, posY, depth / 2.0, window, absolute=True)
            windows.append(window)

    return windows


def generate_colors(objects, color, shader_name="M_house"):
    
    if not objects:
        QMessageBox.warning(None, "Error", "no objects to color")
        return

    # Doit assigner les matériaux à un shading group car un matériaux ne peut etre assigné directement
    # Création d'un shader et shading group
    shader = cmds.shadingNode("lambert", asShader=True, name=shader_name)
    shading_group = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=f"{shader}_SG")
    cmds.connectAttr(f"{shader}.outColor", f"{shading_group}.surfaceShader", force=True)

    cmds.setAttr(f"{shader}.color", color[0], color[1], color[2], type="double3")

    # Assigne le matériau à tout les étages générés
    for obj in objects:
        cmds.sets(obj, edit=True, forceElement=shading_group)


