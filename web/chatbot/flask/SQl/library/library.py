# Create a new page that displays the details of a particular author when we click on their name on the authors page.

# Hint:
# - create a new endpoint that displays the single author page (app.get(/authors/<int:author_id>)) This endpoint will return a page with the author’s information: name, age, and books.
# - Fetch the author’s data including their books from the database in the endpoint and pass it to the single author page. (Use sql join to get the authors and their books)
# - Turn the author’s name on the author’s page into a link that redirects to the particular author’s page when clicked
# #
#
"""
Fantasy & Adventure
Percy Jackson & the Olympians: The Lightning Thief by Rick Riordan A fast-paced, funny adventure following a 12-year-old boy who discovers he is a demigod and must embark on a quest across modern America to clear his name.
Amari and the Night Brothers by B.B. AlstonA high-stakes urban fantasy featuring a young Black girl who discovers a hidden world of magic and secret agent monsters while searching for her missing brother.   Keeper of the Lost Cities by Shannon MessengerA beloved fantasy epic about Sophie Foster, a telepathic girl who learns she isn't human and is whisked away to a magical world filled with secrets.   Realistic Fiction & Heartwarming StoriesWonder by R.J. PalacioA moving story told from multiple perspectives about August Pullman, a boy with facial differences entering a public middle school for the first time.   Front Desk by Kelly YangAn engaging, empowering story based on the author's childhood about Mia Tang, a 10-year-old immigrant girl who manages the front desk of a motel while hiding her family's secrets.   Holes by Louis SacharA clever, interconnected mystery and coming-of-age classic about Stanley Yelnats, a boy sent to a youth detention camp where the inmates are forced to dig holes in the desert every day.   Mystery & Sci-FiA Murder Most Unladylike by Robin StevensSet at a 1930s boarding school, two young friends form a secret detective agency to solve a murder that no one else believes happened.   The Wild Robot by Peter BrownAn atmospheric survival story about Roz, a robot who washes ashore on a remote island and must learn to adapt to nature and bond with the local wildlife.Graphic Novels & Humorous StoriesNew Kid by Jerry CraftA Newbery Medal-winning graphic novel that humorously and honestly tackles themes of fit, class, and identity through Jordan Banks, a 12-year-old starting at a prestigious private school.   The Extraordinary Adventures of Lottie Brooks by Katie KirbyA laugh-out-loud, heavily illustrated diary series capturing the relatable, awkward everyday moments of growing up and entering preNB: 
- The Primary key is the unique identifier for each row in each table.
- The Foreign key is the primary key from one table used to link it to another table

Tables: 

Authors:
- id (primary key)
- name
- age

Books:
- id (primary key)
- title
- year
- author_id: id(Author's table, primary key) => foreign key

ENDPOINTS:

Authors:

GET /authors
GET /authors/<int:id>
POST /authors
PUT /authors/<int:id>
DELETE /authors/<int:id>

BOOKS:

GET /books
GET /books/<int:id>
POST /books
PUT /books/<int:id>
DELETE /books/<int:id>-teen years.


"""
from flask import Flask, render_template, jsonify, request, redirect, url_for
import sqlite3

app = Flask(__name__)


def get_connection():
    conn = sqlite3.connect("library2.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def rows_to_dict(row):
    return dict(row) if row else None


def init_db():
    conn = get_connection()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS authors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        year INTEGER NOT NULL,
        author_id INTEGER NOT NULL,
        FOREIGN KEY (author_id) REFERENCES authors(id)
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.get("/")
def home():
    return render_template("index.html")

# Authors
#---------------------------------------------------
@app.get("/authors")
def get_authors():
    try:
        conn = get_connection()
        result = conn.execute("""
        SELECT authors.id AS author_id, authors.name, authors.age,
        books.id AS book_id, books.title AS book_title, books.year AS book_year
        FROM authors
        LEFT JOIN books on authors.id = books.author_id
        ORDER BY authors.name, books.title
        """).fetchall()

        conn.close()

        authors = {}

        for row in result:
            author_id = row["author_id"]

            if author_id not in authors:
                authors[author_id] = {
                    "id": author_id,
                    "name": row["name"],
                    "age": row["age"],
                    "books": [],
                }

            if row["book_id"] is not None:
                authors[author_id]["books"].append(
                    {
                        "id": row["book_id"],
                        "title": row["book_title"],
                        "year": row["book_year"],
                    }
                )

        authors_list = list(authors.values())
        print(authors_list)
        

        return render_template("authors.html", authors=authors_list)
    except Exception as e:
        print(f"Error occurred: {e}")
        return "error", "Something went wrong"

@app.get("/authors/add")
def add_author():
    return render_template("add_authors2.html")

@app.post("/authors/add")
def create_authors():
    is_json_request = request.is_json
    data = request.get_json(silent=True) or {} if is_json_request else request.form
    name = data.get("name")
    age = data.get("age")

    if name is None or str(name).strip() == "":
        return jsonify({"error": "name is required"}), 400

    try:
        age = int(age) if age not in (None, "") else None
    except (TypeError, ValueError):
        return jsonify({"error": "age must be a whole number"}), 400

    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO authors (name, age) VALUES (?, ?)",
            (str(name).strip(), age),
        )
        conn.commit()
        author_id = cursor.lastrowid
        row = conn.execute("SELECT * FROM authors WHERE id = ?", (author_id,)).fetchone()
        if not is_json_request:
            return redirect("/authors")
        return jsonify(rows_to_dict(row)), 201
    except sqlite3.Error:
        return jsonify({"error": "Something went wrong"}), 500
    finally:
        conn.close()

@app.get("/authors/<int:id>")
def get_author_by_id(id):
    try:
        conn = get_connection()
        row = conn.execute("SELECT * FROM authors WHERE id = ?", (id,)).fetchone()

        if row is None:
            return jsonify({"error": "author not found"}), 404

        return jsonify(dict(row))
    except Exception:
        return jsonify({"error": "Something went wrong"}), 500
    finally:
        conn.close()

@app.get("/authors/<int:author_id>/edit")
def edit_author(author_id):
    conn = None
    try:
        conn = get_connection()
        author = conn.execute(
            "SELECT * FROM authors WHERE id = ?", (author_id,)
        ).fetchone()

        if author is None:
            return jsonify({"error": "author not found"}), 404

        return render_template("EDIT_AUTHORS.html", author=dict(author))
    except sqlite3.Error:
        return jsonify({"error": "Something went wrong"}), 500
    finally:
        if conn is not None:
            conn.close()

@app.post("/authors/<int:id>/edit")
def save_author_edit(id):
    name = request.form.get("name", "").strip()
    age_value = request.form.get("age", "").strip()

    if not name:
        return jsonify({"error": "name is required"}), 400

    try:
        age = int(age_value) if age_value else None
    except ValueError:
        return jsonify({"error": "age must be a whole number"}), 400

    if age is not None and age < 0:
        return jsonify({"error": "age cannot be negative"}), 400

    conn = None
    try:
        conn = get_connection()
        author = conn.execute("SELECT id FROM authors WHERE id = ?", (id,)).fetchone()

        if author is None:
            return jsonify({"error": "author not found"}), 404

        conn.execute(
            "UPDATE authors SET name = ?, age = ? WHERE id = ?",
            (name, age, id),
        )
        conn.commit()
        return redirect("/authors")
    except Exception as e:
        return jsonify({"error": "Something went wrong", "details": str(e)}), 500
    finally:
        if conn is not None:
            conn.close()

@app.put("/authors/<int:id>")
def update_author(id):
    try:
        updated_author = request.get_json(silent=True) or {}
        name = updated_author.get("name")
        age = updated_author.get("age")

        conn = get_connection()
        
        existing_entry = conn.execute("SELECT * FROM authors WHERE id = ?", (id,)).fetchall()
        
        if not existing_entry:
            return jsonify({"error": "Author does not exist"})
        
        conn.execute("UPDATE authors SET name = ?, age = ? WHERE id = ?", (name, age, id))
        conn.commit()

        return jsonify({
            "message": f"Author with id {id} updated successfully"
         })
    except sqlite3.Error:
        return jsonify({"error": "An error occoured"}), 500
    finally:
        conn.close()  

@app.get("/authors/<int:author_id>/books")
def get_books_by_author(author_id):
    conn = get_connection()
    try:
        # 1. Fetch the author first and check if they exist
        author_row = conn.execute("SELECT * FROM authors WHERE id = ?", (author_id,)).fetchone()
        if not author_row:
            conn.close()
            return "Author not found", 404
        
        author = rows_to_dict(author_row) if 'rows_to_dict' in globals() else author_row

        # 2. FIXED: Added JOIN to include author_name so the template doesn't crash
        cursor = conn.execute("""
            SELECT books.id, books.title, books.year, authors.name AS author_name
            FROM books
            JOIN authors ON books.author_id = authors.id
            WHERE books.author_id = ?
            ORDER BY books.title
        """, (author_id,)).fetchall()
        
        books = [rows_to_dict(row) for row in cursor]

        conn.close()
        return render_template("books_by_author.html", books=books, author=author)
        
    except Exception as e:
        print("Error:", e)
        try:
            conn.close()
        except:
            pass
        return "An error occurred while fetching books for the author", 500

@app.route("/authors/delete/<int:id>", methods=["POST", "DELETE"])
def delete_author(id):
    conn = get_connection()
    try:
        row = conn.execute("SELECT * FROM authors WHERE id = ?", (id,)).fetchone()

        if row is None:
            return "Author not found", 404

        conn.execute("DELETE FROM authors WHERE id = ?", (id,))
        conn.commit()
        
        # Redirect back to your authors list pagauthors = conn.execute("SELECT * FROM authors WHERE id = ?", (author_id,)).fetchone()e (update 'list_authors' to your actual function name)
        return redirect(url_for('get_authors'))
        
    except sqlite3.IntegrityError:
        return "Cannot delete author because they have associated books (foreign key constraint).", 409
    except Exception as e:
        return f"An error occurred: {e}", 500
    finally:
        conn.close() 
#__--------------------BOOKS--------------------__
@app.get("/books")
def get_books():
    try:
        conn = get_connection()
        result = conn.execute("""SELECT books.id, books.title, books.year, authors.name AS author_name 
                              FROM books JOIN authors ON books.author_id = authors.id
                              ORDER BY books.title""").fetchall()
        conn.close()

        books = [rows_to_dict(book) for book in result]
        print(books)
           
        return render_template("books.html", books=books)
    
    
    except Exception:
        return jsonify({
            "error": "Something went wrong"
        }), 500
@app.get("/books/add")
def add_book():
    conn = get_connection()
    authors = conn.execute("SELECT * FROM authors").fetchall()
    conn.close()
    authors = [rows_to_dict(author) for author in authors]
    return render_template("add_book.html", authors=authors)

@app.post("/books")
def create_books():
    data = request.form
    title = data.get("title", "")
    author_id = data.get("author_id", "")
    year = data.get("year", "")

    if title is None or str(title).strip() == "":
        return jsonify({"error": "Title is required"}), 400

    if year is None or str(year).strip() == "":
        return jsonify({"error": "Year is required"}), 400  

    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO books (title, author_id, year) VALUES (?, ?, ?)",
            (str(title).strip(), author_id, year),
        )
        conn.commit()
        return redirect("/books")
    except sqlite3.Error:
        return "Error occurred while adding the book", 500
    finally:   
        conn.close()

@app.get("/books/<int:id>")
def get_book_by_id(id):
    try:
        conn = get_connection()
        row = conn.execute("SELECT * FROM books WHERE id = ?;", (id,)).fetchone()

        if row is None:
            return jsonify({"error": "book not found"}), 404

        return jsonify(dict(row))
    except Exception:
        return jsonify({"error": "Something went wrong"}), 500
    finally:
        conn.close()

@app.route("/books/<int:id>/edit", methods=["PUT", "POST"])
def update_book(id):
    try:
        if request.method == "POST":
            updated_book = request.form or request.get_json(silent=True) or {}
            title = updated_book.get("title")
            author_id = updated_book.get("author_id")
            year = updated_book.get("year")

            conn = get_connection()
            
            existing_entry = conn.execute("SELECT * FROM books WHERE id = ?", (id,)).fetchall()
            
            if not existing_entry:
                return jsonify({"error": "Book does not exist"})
            
            if title is None or str(title).strip() == "":
                return jsonify({"error": "Title is required"}), 400
            
            if year is None or str(year).strip() == "":
                return jsonify({"error": "Year is required"}), 400
            
            conn.execute("UPDATE books SET title = ?, author_id = ?, year = ? WHERE id = ?", (title, author_id, year, id))
            conn.commit()

        return redirect("/books")
    except sqlite3.Error:
        return "error" "An error occoured", 500
    finally:
        conn.close()  

@app.get("/books/edit/<int:book_id>")
def get_book_by_id2(book_id):
    conn = get_connection()
    try:
        book = conn.execute("SELECT * FROM books WHERE id = ?;", (book_id,)).fetchone()

        if book is None:
            return jsonify({"error": "Book not found"}), 404

        authors = conn.execute("SELECT id, name FROM authors").fetchall()
        

        authors = [rows_to_dict(author) for author in authors]
        print(book)
        print(authors)
        return render_template("Edit_book.html", book=dict(book), authors=authors)
    except Exception as e:
        print(e)
        return "Something went wrong", 500
    finally:
        conn.close()




@app.route("/books/<int:id>/delete", methods=["POST", "DELETE"])
def delete_book(id):
    try:
        if request.method == "POST" or request.method == "DELETE":
            conn = get_connection()
            row = conn.execute("SELECT * FROM books WHERE id = ?", (id,)).fetchone()

            if row is None:
                conn.close()
                return "book not found", 404

            conn.execute("DELETE FROM books WHERE id = ?", (id,))
            conn.commit()

        return redirect("/books")
    except Exception:
        return "error" "An Error Occurred"
    finally:
       conn.close()

if __name__ == "__main__":
    app.run(debug=True)