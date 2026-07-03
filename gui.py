import functions
import FreeSimpleGUI as gui

label = gui.Text("Type in a to-do")
input_box = gui.InputText(tooltip="Enter todo", key="todo")
add_button = gui.Button("Add")
list_box = gui.Listbox(
    values=functions.get_todos(), key="todos", enable_events=True, size=(45, 10)
)
edit_button = gui.Button("Edit")

window = gui.Window(
    "My Tasks Manager",
    layout=[[[label], [input_box, add_button], [list_box, edit_button]]],
    font=("Helvetica", 25),
)

while True:
    event, values = window.read()
    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values["todo"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["todos"].update(values=todos)
        case "Edit":
            if not values["todos"]:
                gui.popup("Please select a to-do to edit.", title="No selection")
                continue
            todo_to_edit = values["todos"][0]
            new_todo = values["todo"]

            todos = functions.get_todos()
            index = todos.index(todo_to_edit)
            todos[index] = new_todo
            functions.write_todos(todos)
            window["todos"].update(values=todos)
        case "todos":
            window["todo"].update(value=values["todos"][0])
        case gui.WIN_CLOSED:
            break

window.close()
