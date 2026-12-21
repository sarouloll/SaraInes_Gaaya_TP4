import importlib
from HouseGenerator import house_generator
from HouseGenerator import ui

# Reload le module
importlib.reload(house_generator)
importlib.reload(ui)

# Éxécution principale du programme
def show():
    global tool_window
    try:
        tool_window.close()
    except Exception:
        pass
    tool_window = ui.HouseGenerator()
    tool_window.show()

