from maya import cmds
import random

# choses a pouvoir modifier

## checkboxes = 2e etage?
# porte? 
# fenetres?
# - si oui? nbr de fenetres

## déroulement de choix = forme du toit

# valeurs/sliders 
## - largeur
## - hauteur
## - profondeur

# bouton randomize pour ville?
# mettre un range de valeurs paramétrables et randomize x nombre de batiments avec valeurs

# couleurs du building paramétrable
# bouton randomize pour les couleurs 
# idéalement les memes couleurs pour tout les étages et le toit en couleur différente des autres.


def generate_house(self):

    # Connection avec les valeurs entrées
    width = self.width.value()
    height = self.height.value()
    depth = self.depth.value()
    is_checked = self.add_floors.isChecked()

    nbr_floors = self.floors.value() if is_checked else 1


    cmds.undoInfo(openChunk=True) # CTRL Z

    # Applique les valeurs 
    try:
        # Fonctions à exécuter
        cube = create_body(width, height, depth)
        extra_floors(cube, height, is_checked, nbr_floors)
        generate_roof(self, height, nbr_floors, width, depth)
        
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

    if add_floors_checked:
        
        for i in range(1, nbr_floors):
            # Duplique le cube de base
            new_floors = cmds.duplicate(cube, name=f"houseFloors_{i}")[0]
        
            # Positionne l'étage au dessus du précédent.
            floors_y_offset = height * i
            cmds.move(0, floors_y_offset, 0, new_floors, relative=True)

    else:
        return


def generate_roof(self, height, nbr_floors, width, depth):

    roof_type = self.roof_shape.currentText()
    house_height = height * nbr_floors

    if roof_type == "Triangle":

        triangle_roof = cmds.polyPrism( numberOfSides=3,length=2.0,sideLength=2.0, name="triangular_roof")[0]
        cmds.setAttr(f"{triangle_roof}.rotateZ", 90)
        
        cmds.scale(width, height * 0.5, depth, triangle_roof)

        # Positionne le toit sur le dessus de l'édifice
        cmds.move(0, house_height, 0, triangle_roof, relative=True)

    elif roof_type == "Flat":

        flat_roof_height = 0.5
        flat_roof = cmds.polyCube(width=width, height=flat_roof_height, depth=depth, name="flat_roof")[0]
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        cmds.xform(flat_roof, pivots=(0, -flat_roof_height/2.0, 0), objectSpace=True)
        cmds.move(0, house_height, 0, flat_roof, rotatePivotRelative=True, worldSpace=True)

    elif roof_type == "Cone":
        radius = max(width, depth) / 2.0
        cone_roof_height = height
        cone_roof = cmds.polyCone(radius=radius, height=cone_roof_height, name="cone_roof")[0]

        if width != depth:
            cmds.scale(width / (radius * 2.0), 1.0, depth / (radius * 2.0), cone_roof)
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        cmds.xform(cone_roof, pivots=(0, -cone_roof_height/2.0, 0), objectSpace=True)
        cmds.move(0, house_height, 0, cone_roof, rotatePivotRelative=True,  worldSpace=True)


#def generate_color(self):

    #chosen_color = 


