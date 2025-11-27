# To-Do List API (Basic CRUD - Mini Version)
A minimal RESTful To-Do List API built with Flask, using an in-memory store (no database).

## Endpoints
- `GET /todos` - list all todos. Optional query: `?completed=true`
- `GET /todos/<id>` - get a single todo
- `POST /todos` - create a todo. JSON body: `{ "title": "Buy milk", "completed": false, "due": "2025-12-31T12:00:00" }`
- `PUT /todos/<id>` or `PATCH /todos/<id>` - update fields (title, completed, due)
- `DELETE /todos/<id>` - delete a todo
- `POST /reset` - (dev) reset in-memory store

## Run
```bash
pip install -r requirements.txt
python app.py
```
The server runs on `http://127.0.0.1:5000`.

## Examples (curl)
See `examples.sh` for sample curl requests.

## Notes
- The store is in-memory; restarting the server clears all todos.
- This project is for learning/demo only.
