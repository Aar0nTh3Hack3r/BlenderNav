# Change camera hotkeys in CameraTool

from UM.Event import MouseEvent
from UM.PluginObject import PluginObject

def getMetaData():
    return {}

def register(app):
    # type(app) is declared in /usr/lib/python3/dist-packages/cura/CuraApplication.py
    
    # Method 1: Overwrite the app's runWithGUI method
    #type(app).runWithGUI = lambda s: print(s)

    # Method 2: get the CameraTool, and modify some methods
    cam_tool = type(app.getController().getTool("CameraTool"))
    cam_tool.moveEvent = lambda self, event: MouseEvent.MiddleButton in event.buttons and self._shift_is_active is True # shift -> mousewheel
    cam_tool.rotateEvent = lambda self, event: MouseEvent.MiddleButton in event.buttons  # mousewheel
    
    return {"dummy_plugin": PluginObject()}
