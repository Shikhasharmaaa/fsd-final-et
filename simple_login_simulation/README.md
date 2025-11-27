# Simple Login Simulation (No DB)
This is a minimal Flask web application that demonstrates a simple login/register flow using an in-memory user store (no database).

## Features
- Register new users (stored in memory until the server restarts)
- Login with username and password
- Passwords are hashed using Werkzeug utilities
- Session-based login (Flask session)
- A small dashboard showing currently registered users

## Test account
- Username: `test`
- Password: `test123`

## Requirements
- Python 3.8+
- Install dependencies:
  ```
  pip install -r requirements.txt
  ```

## Run
```
python app.py
```
Then open http://127.0.0.1:5000 in your browser.

## Notes
- This is for learning/demo purposes only. Do NOT use in production as-is.
- The user store is in-memory (a Python dict). Restarting the server will reset users.
- Change `app.secret_key` in `app.py` before deploying anywhere.
