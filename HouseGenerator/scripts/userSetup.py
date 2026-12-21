from maya import cmds

def _init_HouseGenerator():
    from HouseGenerator import shelf
    shelf.create_shelf()

if not cmds.about(batch=True):
    cmds.evalDeferred(_init_HouseGenerator)