from maya import cmds
import random

# choses a pouvoir modifier

## checkboxes = 2e etage?
# porte? 
# fenetres?
# - si oui? nbr de fenetres

# déroulement de choix = forme du toit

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
    nbr_floors = self.floors.value()
    

    cmds.undoInfo(openChunk=True) # CTRL Z

    # Applique les valeurs 
    try:
        # Fonctions à exécuter
        cube = create_body(width, height, depth)
        extra_floors(cube, height, is_checked, nbr_floors)
        generate_roof(self, height, nbr_floors)
        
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


def generate_roof(self, height, nbr_floors):

    roof_type = self.roof_shape.currentText()
    house_height = height * nbr_floors

    if roof_type == "Triangle":
        triangle_roof = cmds.polyPrism( numberOfSides=3,length=2.0,sideLength=2.0, name="triangular_roof")[0]
        cmds.setAttr(f"{triangle_roof}.rotateZ", 90)

        # Positionne le toit sur le dessus de l'édifice
        cmds.move(0, house_height, 0, triangle_roof, relative=True)

    elif roof_type == "Flat":

        flat_roof = cmds.polyCube(width=1, height=0.5, depth=1, name="flat_roof")[0]
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        ##cmds.xform(flat_roof,worldSpace=True,pivots=(0, 0, 0))
        ##cmds.move(0, house_height, 0, flat_roof, relative=True)


    elif roof_type == "Cone":
        
        cone_roof = cmds.polyCone(name="flat_roof")[0]
        
        # Déplace le pivot et positionne le toit sur le dessus de l'édifice
        ##cmds.xform(cone_roof, pivots=(0, -height / 2.0, 0), objectSpace=True)
        ##cmds.move(0, house_height, 0, cone_roof, relative=True)







# ________________________________________________________________________________________________________________________________
## def create_animation(self):
#   # Appliquer sur les éléments séléctionnées
#   selectionList = cmds.ls (selection=True, type='transform')

##   # Connection avec les valeurs entrées dans les spinbox
##   duration = self.duration.value()
##   step = self.step.value()

#   # Définition de mes frames de début et de fin
#   startFrame = int(cmds.playbackOptions(query=True, min=True))
#   endFrame = startFrame + duration

##   cmds.undoInfo(openChunk=True) # CTRL Z

#   ## Applique les valeurs 
##   try:

#       attributes = [ 'translateX', 'translateY', 'translateZ', 'rotateX', 'rotateY', 'rotateZ', 'scaleX', 'scaleY', 'scaleZ']

#       # Supprime les anciennes données quand les valeurs sont changées + bouton Create
#       cmds.cutKey(selectionList, time=(startFrame, endFrame), attribute=attributes, clear=True)

##       # Fonctions à exécuter 
#       translation_animation(self, selectionList, startFrame, endFrame)
#       rotation_animation(self, selectionList, startFrame, endFrame)
#       scale_animation(self, selectionList, startFrame, endFrame)

#       attributes = [ 'translateX', 'translateY', 'translateZ', 'rotateX', 'rotateY', 'rotateZ', 'scaleX', 'scaleY', 'scaleZ']

#       for object in selectionList:

#         cmds.keyTangent(object, inTangentType='spline', outTangentType='spline')
#         cmds.playbackOptions(minTime=startFrame, maxTime=endFrame)


#       cmds.bakeResults(selectionList, sampleBy = step, preserveOutsideKeys=True, sparseAnimCurveBake = False, attribute = attributes)
#       # Cherche la valeur de la frame 
#       cmds.currentTime(startFrame)

#       # Dans les objects sélectionnées, attribuer la même valeur à la frame de fin pour boucler l'anim
#       for object in selectionList:

#         for attribute in attributes:
#           firstValue = cmds.getAttr(f"{object}.{attribute}")
#           cmds.setKeyframe(object, attribute=attribute, time=endFrame, value=firstValue)

##   finally:
##       cmds.undoInfo(closeChunk=True) # CTRL Z


## def translation_animation(self, selectionList, startFrame, endFrame):

#   for frame in range(startFrame + self.step.value(), endFrame, self.step.value()):

#     for object in selectionList:
#       cmds.setKeyframe(object, time=frame, attribute='translateX', value=random.uniform(self.translate_minX.value(), self.translate_maxX.value()))
#       cmds.setKeyframe(object, time=frame, attribute='translateY', value=random.uniform(self.translate_minY.value(), self.translate_maxY.value()))
#       cmds.setKeyframe(object, time=frame, attribute='translateZ', value=random.uniform(self.translate_minZ.value(), self.translate_maxZ.value()))

      

# def rotation_animation(self, selectionList, startFrame, endFrame):

#   for frame in range(startFrame + self.step.value(), endFrame, self.step.value()):

#     for object in selectionList:
#       cmds.setKeyframe(object, time=frame, attribute='rotateX', value=random.uniform(self.rotate_minX.value(), self.rotate_maxX.value()))
#       cmds.setKeyframe(object, time=frame, attribute='rotateY', value=random.uniform(self.rotate_minY.value(), self.rotate_maxY.value()))
#       cmds.setKeyframe(object, time=frame, attribute='rotateZ', value=random.uniform(self.rotate_minZ.value(), self.rotate_maxZ.value()))




# def scale_animation(self, selectionList, startFrame, endFrame):

#   for frame in range(startFrame + self.step.value(), endFrame, self.step.value()):

#     for object in selectionList:
#       cmds.setKeyframe(object, time=frame, attribute='scaleX', value=random.uniform(self.scale_minX.value(), self.scale_maxX.value()))
#       cmds.setKeyframe(object, time=frame, attribute='scaleY', value=random.uniform(self.scale_minY.value(), self.scale_maxY.value()))
#       cmds.setKeyframe(object, time=frame, attribute='scaleZ', value=random.uniform(self.scale_minZ.value(), self.scale_maxZ.value()))