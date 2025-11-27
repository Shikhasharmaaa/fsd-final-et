from flask import Flask, jsonify, request, abort
from werkzeug.exceptions import BadRequest
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory todos store. Each todo is a dict:
# { "id": int, "title": str, "completed": bool, "created_at": isoformat, "due": isoformat or None }
todos = []
next_id = 1

def get_next_id():
    global next_id
    nid = next_id
    next_id += 1
    return nid

def find_todo(todo_id):
    for t in todos:
        if t["id"] == todo_id:
            return t
    return None

@app.route("/todos", methods=["GET"])
def list_todos():
    # Optional query parameters: ?completed=true/false
    comp = request.args.get("completed")
    if comp is not None:
        comp_val = comp.lower() in ("1", "true", "yes")
        filtered = [t for t in todos if t["completed"] == comp_val]
        return jsonify(filtered)
    return jsonify(todos)

@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    t = find_todo(todo_id)
    if not t:
        return jsonify({"error": "Not found"}), 404
    return jsonify(t)

@app.route("/todos", methods=["POST"])
def create_todo():
    if not request.is_json:
        raise BadRequest("JSON body required")
    data = request.get_json()
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    completed = bool(data.get("completed", False))
    due = data.get("due")  # optional ISO date string
    try:
        if due:
            # validate ISO format minimal
            datetime.fromisoformat(due)
    except Exception:
        return jsonify({"error": "Invalid 'due' date format. Use ISO format, e.g. 2025-12-31T15:30:00"}), 400

    todo = {
        "id": get_next_id(),
        "title": title,
        "completed": completed,
        "created_at": datetime.utcnow().isoformat() + "Z",
        "due": due
    }
    todos.append(todo)
    return jsonify(todo), 201

@app.route("/todos/<int:todo_id>", methods=["PUT", "PATCH"])
def update_todo(todo_id):
    t = find_todo(todo_id)
    if not t:
        return jsonify({"error": "Not found"}), 404
    if not request.is_json:
        raise BadRequest("JSON body required")
    data = request.get_json()
    title = data.get("title")
    if title is not None:
        title = str(title).strip()
        if not title:
            return jsonify({"error": "Title cannot be empty"}), 400
        t["title"] = title
    if "completed" in data:
        t["completed"] = bool(data.get("completed"))
    if "due" in data:
        due = data.get("due")
        try:
            if due:
                datetime.fromisoformat(due)
        except Exception:
            return jsonify({"error": "Invalid 'due' date format."}), 400
        t["due"] = due
    return jsonify(t)

@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    t = find_todo(todo_id)
    if not t:
        return jsonify({"error": "Not found"}), 404
    todos.remove(t)
    return jsonify({"deleted": todo_id})

@app.route("/reset", methods=["POST"])
def reset_store():
    # Helper for tests/dev: clears the in-memory store
    global todos, next_id
    todos = []
    next_id = 1
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    app.run(debug=True)
