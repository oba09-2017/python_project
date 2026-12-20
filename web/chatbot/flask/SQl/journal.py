from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


def get_connection():
    conn = sqlite3.connect("journal.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return jsonify({"message": "Welcome to your Journal."})

# Authors
#---------------------------------------------------
@app.get("/authors")
def get_authors():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM authors").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

# Entries
@app.get("/journal")
def get_entries():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM entries ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.get("/journal/<int:id>")
def get_entry_by_id(id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM entries WHERE id = ?", (id,)).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "entry not found"}), 404

    return jsonify(dict(row))


@app.post("/journal")
def create_entry():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "Untitled")
    content = data.get("content")

    if content is None or str(content).strip() == "":
        return jsonify({"error": "content is required"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO entries (title, content) VALUES (?, ?)",
        (title, str(content).strip()),
    )
    conn.commit()
    entry_id = cursor.lastrowid
    row = conn.execute("SELECT * FROM entries WHERE id = ?", (entry_id,)).fetchone()
    conn.close()

    return jsonify(dict(row)), 201





@app.delete("/journal/<int:id>")
def delete_entry(id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM entries WHERE id = ?", (id,)).fetchone()

    if row is None:
        conn.close()
        return jsonify({"error": "entry not found"}), 404

    conn.execute("DELETE FROM entries WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "entry deleted", "id": id})

@app.put("/journal/<int:id>")
def update_entry(id):
    updated_entry = request.get_json(silent=True) or {}
    title = updated_entry.get("title")
    content = updated_entry.get("content")
    
    conn = get_connection()
    
    existing_entry = conn.execute("SELECT * FROM entries WHERE id = ?", (id,))
    
    if not existing_entry:
        return jsonify({"error": "Entry does not exist"})
    
    conn.execute("UPDATE entries SET title = ?, content = ? WHERE id = ?", (title, content, id))
    conn.commit()
    conn.close

    return jsonify({
        "message": f"Entry with id {id} updates sucessfully"
    })


@app.patch("/journal/<int:id>")
def patch_entry(id):
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"error": "JSON object is required"}), 400

    conn = get_connection()
    row = conn.execute("SELECT * FROM entries WHERE id = ?", (id,)).fetchone()

    if row is None:
        conn.close()
        return jsonify({"error": "entry not found"}), 404

    title = data.get("title", row["title"])
    content = data.get("content", row["content"])
    if content is None or str(content).strip() == "":
        conn.close()
        return jsonify({"error": "content cannot be empty"}), 400

    conn.execute(
        "UPDATE entries SET title = ?, content = ? WHERE id = ?",
        (title, str(content).strip(), id),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM entries WHERE id = ?", (id,)).fetchone()
    conn.close()

    return jsonify(dict(row))


if __name__ == "__main__":
    app.run(debug=True)
