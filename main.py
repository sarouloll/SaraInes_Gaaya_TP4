import importlib
import house_generator
import ui

importlib.reload(ui)
importlib.reload(house_generator)

# Éxécution principale du programme
def main():
    global tool_window
    try:
        tool_window.close()
    except Exception:
        pass
    tool_window = ui.HouseGenerator()
    tool_window.show()

main()
