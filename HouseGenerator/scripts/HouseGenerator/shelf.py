from maya import cmds
from maya import mel


def create_shelf():
    shelf_name = "HouseGenerator"
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(shelf_name, exists=True):
        buttons = cmds.shelfLayout(shelf_name, query=True, childArray=True) or []
        for button in buttons:
            cmds.deleteUI(button)
    else:
        cmds.shelfLayout(shelf_name, parent=top_shelf)

    cmds.shelfButton(
        parent=shelf_name,
        label="HouseGenerator",
        annotation="Ouvrir House Generator",
        image1="HouseGenerator.png",
        imageOverlayLabel="HouseGenerator",
        command="import importlib, HouseGenerator.main; importlib.reload(HouseGenerator.main); HouseGenerator.main.show()",
        sourceType="python",
    )