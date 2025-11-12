from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
CORS(app)

DB_PATH = "sql_runner.db"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# -------------------- REGISTER --------------------
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)
    try:
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                    (username, generate_password_hash(password)))
        conn.commit()
        return jsonify({"message": "✅ User registered successfully"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "User already exists"}), 400
    finally:
        conn.close()


# -------------------- LOGIN --------------------
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cur.fetchone()

    if user and check_password_hash(user["password"], password):
        # ✅ Store login timestamp
        cur.execute("""
            CREATE TABLE IF NOT EXISTS login_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                login_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cur.execute("INSERT INTO login_history (username) VALUES (?)", (username,))
        conn.commit()

        conn.close()
        return jsonify({"message": "✅ Login successful"})
    else:
        conn.close()
        return jsonify({"error": "Invalid credentials"}), 401


# -------------------- RUN ANY SQL QUERY --------------------
@app.route('/api/run', methods=['POST'])
def run_query():
    data = request.json
    query = data.get("query")
    username = data.get("username", "guest")

    if not query:
        return jsonify({"error": "No SQL query provided"}), 400

    conn = get_conn()
    cur = conn.cursor()

    try:
        cur.execute(query)

        if query.strip().lower().startswith("select"):
            rows = [dict(row) for row in cur.fetchall()]
            columns = [desc[0] for desc in cur.description]
            result = {"columns": columns, "data": rows}
        else:
            conn.commit()
            result = {"message": "✅ Query executed successfully."}

        cur.execute("""
            CREATE TABLE IF NOT EXISTS query_history (
                user TEXT,
                query TEXT
            )
        """)
        cur.execute("INSERT INTO query_history (user, query) VALUES (?, ?)", (username, query))
        conn.commit()

        return jsonify(result)

    except sqlite3.Error as e:
        return jsonify({"error": f"❌ SQL Error: {e}"}), 400

    except Exception as e:
        return jsonify({"error": f"⚠️ Unexpected Error: {e}"}), 400

    finally:
        conn.close()


# -------------------- TABLE LIST --------------------
@app.route('/api/tables', methods=['GET'])
def get_tables():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
    tables = [row[0] for row in cur.fetchall()]
    conn.close()
    return jsonify(tables)


# -------------------- TABLE INFO --------------------
@app.route('/api/table/<name>', methods=['GET'])
def get_table_info(name):
    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute(f"PRAGMA table_info({name});")
        columns = [{"name": r[1], "type": r[2]} for r in cur.fetchall()]
        cur.execute(f"SELECT * FROM {name} LIMIT 5;")
        data = [dict(row) for row in cur.fetchall()]
        return jsonify({"columns": columns, "sample": data})
    except sqlite3.Error as e:
        return jsonify({"error": f"SQL Error: {e}"}), 400
    finally:
        conn.close()


# -------------------- QUERY HISTORY --------------------
@app.route('/api/history/<username>', methods=['GET'])
def get_history(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS query_history (user TEXT, query TEXT)")
    cur.execute("SELECT query FROM query_history WHERE user=? ORDER BY rowid DESC LIMIT 5", (username,))
    history = [r[0] for r in cur.fetchall()]
    conn.close()
    return jsonify(history)


# -------------------- ADMIN DASHBOARD --------------------
@app.route('/api/admin/users', methods=['GET'])
def admin_users():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.username, 
               MAX(l.login_time) as last_login
        FROM users u
        LEFT JOIN login_history l ON u.username = l.username
        GROUP BY u.username
        ORDER BY last_login DESC
    """)
    users = [dict(row) for row in cur.fetchall()]
    conn.close()
    return jsonify(users)


# -------------------- MAIN --------------------
if __name__ == "__main__":
    print("🚀 Starting Flask SQL Runner backend...")
    app.run(debug=True)
