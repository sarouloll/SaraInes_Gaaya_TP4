from maya import cmds
import random
from PySide6.QtWidgets import (QMessageBox)


def generate_house(self):

    # Récupération des valeurs 
    width = self.width.value()
    height = self.height.value()
    depth = self.depth.value()
    is_checked = self.add_floors.isChecked()
    nbr_windows = self.windows.value()
    
    # Si la case est cochée, récuperer la valeur
    # Si elle n'est pas cochée, forcer le nombre d'étage à seulement 1
    nbr_floors = self.floors.value() if is_checked else 1
    
    # Récupération des couleurs
    # Couleurs par défaut en gris (0.8, 0.8, 0.8)
    house_color = getattr(self, "house_color", (0.8, 0.8, 0.8))
    roof_color = getattr(self, "roof_color", (0.8, 0.8, 0.8))
    windows_color = getattr(self, "windows_color", (0.8, 0.8, 0.8))
    
    cmds.undoInfo(openChunk=True) # CTRL Z

    # Éxécution des fonctions
    try:
        # Créer le premier étage de base 
        cube = create_body(width, height, depth)
        all_floors = [cube] # Liste contenant les étages (pour attribution de couleurs)
        # Créer les autres étages 
        floors = extra_floors(cube, height, is_checked, nbr_floors)

        # Ajoute les étages supplémentaire à la liste
        if floors:
            all_floors.extend(floors)

        # Créer le toit et les fenetres
        roof = generate_roof(self, height, nbr_floors, width, depth)
        windows = generate_fenestration(self, nbr_windows, height, is_checked, width, depth, nbr_floors)

        # Ajout des couleurs aux objets
        generate_colors(all_floors, house_color, shader_name="M_walls")
        if roof:
            generate_colors([roof], roof_color, shader_name="M_roof")

        if windows:
            generate_colors(windows, windows_color, shader_name="M_windows")
        
    finally:

        cmds.undoInfo(closeChunk=True) # CTRL Z        


def create_body(width, height, depth):
    # Création du cube de base pour le 1er étage
    cube = cmds.polyCube(width=width, height=height, depth=depth, name="houseBody")[0]
    # Déplacer le cube vers le haut
    cmds.move(0, height / 2, 0, cube)
    # Déplacer le pivot à la base du cube
    cmds.xform(cube,worldSpace=True,pivots=(0, 0, 0))
    return cube


def extra_floors(cube, height, add_floors_checked, nbr_floors):
    # Liste des étages générés
    generated_floors = []

    if add_floors_checked:
        
        for i in range(1, nbr_floors):
            # Duplique le cube de base
            new_floors = cmds.duplicate(cube, name=f"houseFloors_{i}")[0]
        
            # Positionne l'étage au dessus du précédent.
            floors_y_offset = height * i
            cmds.move(0, floors_y_offset, 0, new_floors, relative=True)
            # Ajout des nouveaux étages à la liste
            generated_floors.append(new_floors)
           
    # Message d'erreur si nombre entré mais case unchecked
    elif nbr_floors > 1:
        QMessageBox.warning(None,"Error", "Add more floors unchecked, please activate to generate additionnal floors.")
        
    return generated_floors


def generate_roof(self, height, nbr_floors, width, depth):
    # Cherche le type de toit sélectionné
    roof_type = self.roof_shape.currentText()
    house_height = height * nbr_floors

    if roof_type == "Triangle":

        triangle_roof = cmds.polyPrism( numberOfSides=3,length=2.0,sideLength=2.0, name="triangular_roof")[0]
        cmds.setAttr(f"{triangle_roof}.rotateZ", 90)

        # Pivot au centre de la géométrie d'un triangle équilatéral
        cmds.xform(triangle_roof, pivots=(0, -0.57735, 0), worldSpace=True)
        cmds.scale(width * 1.1, height * 0.5, depth * 1.1, triangle_roof)

        # Positionne le toit sur le dessus de l'édifice
        cmds.move(0, house_height, 0, triangle_roof, rotatePivotRelative=True)
        
        return triangle_roof

    elif roof_type == "Flat":
        # Hauteur de base
        flat_roof_height = 0.5
        # Création du toit
        flat_roof = cmds.polyCube(width=width, height=flat_roof_height, depth=depth, name="flat_roof")[0]
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        cmds.xform(flat_roof, pivots=(0, -flat_roof_height/2.0, 0), objectSpace=True)
        cmds.move(0, house_height, 0, flat_roof, rotatePivotRelative=True, worldSpace=True)

        return flat_roof

    elif roof_type == "Cone":
        # Valeurs de base pour s'assurer que le cone soit plus large que les étages
        border = 1.5
        radius = (max(width, depth) /2 ) * border
        cone_roof_height = height
        # Création du toit
        cone_roof = cmds.polyCone(radius=radius, height=cone_roof_height, name="cone_roof")[0]

        # Étirer le cone si les étages sont en rectangles 
        if width != depth:
            cmds.scale((width * border) / (radius * 2.0), 1.0, (depth * border) / (radius * 2.0), cone_roof)
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        cmds.xform(cone_roof, pivots=(0, -cone_roof_height/2.0, 0), objectSpace=True)
        cmds.move(0, house_height, 0, cone_roof, rotatePivotRelative=True,  worldSpace=True)

        return cone_roof


def generate_fenestration(self, nbr_windows, height, add_floors_checked, width, depth, nbr_floors):
    # Liste des fenetres générés
    windows = []

    # Si aucune fenetres, garder la liste vide
    if nbr_windows <= 0:
        return []

    # Valeurs de base pour les dimensions fenetres
    width_space = width * 0.8
    width_slot = width_space / nbr_windows
    window_width = min(0.4, width_slot * 0.7)
    window_height = 0.40 * height
    window_depth = min(0.2, depth * 0.2)
    window_offset = 0.075 * height
    window_PosZ = depth / 2.0

    # Calcule le nombre d'étages dans la maison, sinon garder juste le 1er
    total_floors = nbr_floors if add_floors_checked else 1

    # Passe au travers tout les étages
    for f in range(total_floors):
        # Loop des fenetres
        for w in range(nbr_windows):
            # Création des fenetres
            window = cmds.polyCube(width=window_width, height=window_height, depth=window_depth, name=f"window_{f}_{w}")[0]
            posX = -width_space / 2.0 + width_slot * (w + 0.5) # Position horizontale
            posY = (f + 0.5) * height # Position verticale
            cmds.move(posX, posY, depth / 2.0, window, absolute=True) # Déplacement des fenetres
            # Ajout des fenetres à la liste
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
    # Connecte la couleur au shader
    cmds.connectAttr(f"{shader}.outColor", f"{shading_group}.surfaceShader", force=True)
    # Modifie la couleur avec le RGB choisi.
    cmds.setAttr(f"{shader}.color", color[0], color[1], color[2], type="double3")

    # Assigne le matériau à tout les étages générés
    for obj in objects:
        cmds.sets(obj, edit=True, forceElement=shading_group)


