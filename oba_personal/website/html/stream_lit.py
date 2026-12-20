from datetime import datetime as dt

todo_new_content = Element("todo-new-content")
todo_list_container = Element("todo-list-container")
todo_template = Element("todo-template").select(".todo-item", from_content=True)

todos = []
todo_html_map = {}

def add_todo(*args, **kwargs):
    if not todo_new_content.element.value:
        return None
    
    todo_id = f"todo-{len(todos)}"

    todo = {
        "id": todo_id,
        "content": todo_new_content.element.value,
        "completed": False,
        "created_on": str(dt.now())
    }
    
    todos.append(todo)

    todo_html = todo_template.clone(todo_id)
    todo_html_content = todo_html.select("p")
    todo_html_content.element.innerHTML = todo["content"]
    todo_list_container.element.appendChild(todo_html.element)
    
    todo_html_map[todo_id] = {"todo": todo, "html": todo_html, "content": todo_html_content}

    todo_new_content.element.value = ""

    def mark_todo_check(o=None):
        todo["completed"] = not todo["completed"]
        
        if todo["completed"]:
            todo_html_content.element.classList.add("completed")
        else:
            todo_html_content.element.classList.remove("completed")

    todo_html_check = todo_html.select("input")
    todo_html_check.element.onchange = mark_todo_check
    
    todo_html_remove = todo_html.select("button")
    
    def make_remove_handler(tid):
        def handler(e):
            if tid in todo_html_map:
                todo_ref = todo_html_map[tid]["todo"]
                if todo_ref in todos:
                    todos.remove(todo_ref)
                del todo_html_map[tid]
            todo_html.element.remove()
        return handler
    
    todo_html_remove.element.onclick = make_remove_handler(todo_id)

    def keypress_event(e):
        if e.key == "Enter":
            add_todo()

    todo_new_content.element.onkeypress = keypress_event

def save_todos(*args, **kwargs):
    import json
    todos_data = json.dumps(todos, default=str)
    print("Todos saved:", todos_data)
    print(f"Total todos: {len(todos)}")
    alert(f"Saved {len(todos)} todos!")