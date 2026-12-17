import os
import sys
import importlib
import house_generator
import ui

# # Trouve manuellement le path pour éviter les erreurs de communications entre modules
# a_path = os.path.abspath(__file__)
# a_folder_path = os.path.dirname(a_path)
# sys.path.append(a_folder_path)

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
