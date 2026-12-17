from maya import cmds

# choses a pouvoir modifier

# checkboxes = 2e etage?
# porte? 
# fenetres?
# - si oui? nbr de fenetres

# déroulement de choix = forme du toit

# valeurs/sliders 
# - largeur
# - hauteur
# - profondeur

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
        
    finally:

        cmds.undoInfo(closeChunk=True) # CTRL Z        


def create_body(width, height, depth):
    cube = cmds.polyCube(width=width, height=height, depth=depth, name="houseBody")[0]
    return cube

def extra_floors(cube, height, add_floors_checked, nbr_floors):

    if add_floors_checked:
        
        for i in range(1, nbr_floors + 1):
        # Duplique le cube de base
            new_floors = cmds.duplicate(cube, name=f"houseFloors_{i}")[0]
        
            # Positionne l'étage au dessus du précédent.
            y_offset = height * i
            cmds.move(0, y_offset, 0, new_floors, relative=True)

    else:

        return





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