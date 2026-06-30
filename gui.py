import functions
import FreeSimpleGUI as gui

label = gui.Text("Type in a to-do")
input_box = gui.InputText(tooltip="Enter todo", key="todo")
add_button = gui.Button("Add")

window = gui.Window("My Tasks Manager", layout=[[[label], [input_box, add_button]]])
window.read()
window.close()
