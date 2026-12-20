from flask import render_template, jsonify, request, redirect, Flask
import sqlite3 as sql




# @app.delete('/movies/<int:id>')
# def delete_movie(id):
#     try:
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("DELETE FROM movies WHERE id = ?", (id,))
#         conn.commit()
#     except Exception as e:
#         print(f"Error occurred while deleting movie: {e}")
#         return "Error occurred while deleting movie", 500
#     finally:
#         conn.close()
#     return jsonify({"success": True})


# @app.get('/movies/<int:id>/edit')
# def edit_movie(id):
#     try:
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM movies WHERE id = ?", (id,))
#         row = cursor.fetchone()
#         if not row:
#             return "Movie not found", 404
#         movie = rows_to_dict(row)
#     except Exception as e:
#         print(f"Error occurred while fetching movie: {e}")
#         return "Error occurred while fetching movie", 500
#     finally:
#         conn.close()
#     return render_template('edit_movie.html', movie=movie)


# @app.post('/movies/<int:id>')
# def update_movie(id):
#     try:
#         data = request.get_json() or request.form
#         title = data.get('title')
#         file_path = data.get('file_path')
#         playback_json = data.get('playback_json', '{}')
#         metadata_json = data.get('metadata_json', '{}')

#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("""
#             UPDATE movies
#             SET title = ?, file_path = ?, playback_json = ?, metadata_json = ?, updated_at = CURRENT_TIMESTAMP
#             WHERE id = ?
#         """, (title, file_path, playback_json, metadata_json, id))
#         conn.commit()
#     except Exception as e:
#         print(f"Error occurred while updating movie: {e}")
#         return "Error occurred while updating movie", 500
#     finally:
#         conn.close()
#     return redirect(f'/movies/{id}')


# if __name__ == '__main__':
#     app.run(debug=True)
app = Flask(__name__)

def get_connection():
    conn = sql.connect("movie_player.db")
    conn.row_factory = sql.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn     

def rows_to_dict(row):
    return dict(row) if row else None

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    conn.execute("""
    CREATE TABLE IF NOT EXISTS movies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        year INTEGER,
        duration TEXT,
        rating FLOAT,
        genre TEXT,
        image_path TEXT,
        watch_later BOOLEAN DEFAULT 0,
        director TEXT,
        starring TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")

    conn.execute("""CREATE TABLE IF NOT EXISTS system_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    name TEXT,
    payload_json TEXT
                );""")
    
    conn.execute("""CREATE TABLE IF NOT EXISTS watchlist (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        movie_id INTEGER,
        added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (movie_id) REFERENCES movies(id)
    )""")

    conn.commit()
    conn.close()

# Initialize database on startup
init_db()


@app.get('/')
def index():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM movies")
        movies = [rows_to_dict(row) for row in cursor.fetchall()]
    except Exception as e:
        print(f"Error fetching movies: {e}")
        movies = []
    finally:
        conn.close()
    return render_template('index.html', movies=movies)


@app.get('/movies/search')
def search_movies():
    title = request.args.get('title', '')
    conn = get_connection()
    try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM movies WHERE title LIKE ?", (f'%{title}%',))
            movies = [rows_to_dict(row) for row in cursor.fetchall()]
            return jsonify(movies)
    except Exception as e:
            print(f"Error occurred while searching movies: {e}")
            return "Error occurred while searching movies", 500
    finally:
        conn.close()
           


@app.get('/movies/filter')
def filter_movies():
    genre = request.args.get('genre', '')
    conn = get_connection()
    try:
        cursor = conn.cursor()
        result = cursor.execute("SELECT * FROM movies WHERE genre LIKE ?", (f'%{genre}%',))
        movies = [rows_to_dict(row) for row in result.fetchall()]
    except Exception as e:
        print(f"Error occurred while filtering movies: {e}")
        return "Error occurred while filtering movies", 500
    finally:
        conn.close()
    return jsonify(movies)


@app.post('/movies/<int:id>/add_to_watchlist')
def add_to_watchlist(id):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE movies
            SET watch_later = 1
            WHERE id = ?
            """,
            (id,)
        )
        conn.commit()     
        return redirect("/movies/watchlist")
    except Exception as e:
        print(f"Error occurred while adding movie to watchlist: {e}")
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()

@app.get('/movies/watchlist')
def get_watchlist():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM movies WHERE watch_later = 1
        """)
        watchlist_movies = [rows_to_dict(row) for row in cursor.fetchall()]
    except Exception as e:
        print(f"Error occurred while fetching watchlist: {e}")
        return "Error occurred while fetching watchlist", 500
    finally:
        conn.close()
    return render_template('watch_list.html', movies=watchlist_movies)


@app.get('/movies/add')
def add_movie_form():
    # No database connection needed just to render an HTML form
     return render_template('add_movie.html')



@app.post('/movies')
def add_movie():
    conn = None
    try:
        data = request.get_json() if request.is_json else request.form
        title = (data.get('title') or '').strip()
        year = data.get('year')
        duration = data.get('duration')
        rating = data.get('rating')
        genre = data.get('genre')
        description = (data.get('description') or '').strip()
        director = data.get('director')
        starring = data.get('starring')
        image_path = data.get('image_path')
        if not title or not description:
            return "Title and description are required", 400

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO movies (title, year, duration, rating, genre, description, director, starring, image_path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (title, year, duration, rating, genre, description, director, starring, image_path))
        conn.commit()
    
        return redirect("/")
    
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Error occurred while adding movie: {e}")
        return "Error occurred while adding movie", 500
    finally:
        if conn:
            conn.close()


@app.route('/movies/<int:id>/update', methods=['POST, PUT'])
def update_movie(id):
    conn = get_connection()
    try:
        data = request.get_json() or request.form
        title = data.get('title')
        file_path = data.get('file_path')
        playback_json = data.get('playback_json', '{}')
        metadata_json = data.get('metadata_json', '{}')

        cursor = conn.cursor()
        cursor.execute("""
             UPDATE movies
             SET title = ?, file_path = ?, playback_json = ?, metadata_json = ?, updated_at = CURRENT_TIMESTAMP
             WHERE id = ?
         """, (title, file_path, playback_json, metadata_json, id))
        conn.commit()
        return redirect('/')
    except Exception as e:
         print(f"Error occurred while updating movie: {e}")
         return "Error occurred while updating movie", 500
    finally:
         conn.close()



@app.route('/movies/<int:id>/edit', methods=['GET', 'POST'])
def edit_movie(id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM movies WHERE id = ?", (id,))
        row = cursor.fetchone()
        if not row:
            return "Movie not found", 404
        movie = rows_to_dict(row)
        redirect("/")
    except Exception as e:
        print(f"Error occurred while fetching movie: {e}")
        return "Error occurred while fetching movie", 500
    finally:
        conn.close()
    return render_template('edit_movie.html', movie=movie)



@app.patch("/movies/<int:id>")
def patch_movie(id):
    conn = get_connection()
    try:
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form
            
        if not data:
            return jsonify({"error": "can't be empty"}), 400
        
        fields = []
        values = []
        
        for key, value in data.items():
            fields.append(f"{key}=?")
            values.append(value)
            
        values.append(id)
        
        query = f"""UPDATE movies SET {', '.join(fields)}, 
                updated_at=CURRENT_TIMESTAMP WHERE id=?"""
        conn.execute(query, values)
        conn.commit()

        return jsonify({"message": "Movie updated"}), 200

    except Exception as e:
        print(e)
        return jsonify({"error": "Something went wrong"}), 500
    finally:
        conn.close()
@app.get("/movies/<int:id>")
def get_movie(id):
    db = get_connection()
    cursor = db.execute("SELECT * FROM movies WHERE id=?", (id,))
    movie = cursor.fetchone()

    highest_rated_movies = db.execute("SELECT * FROM movies ORDER BY rating DESC LIMIT 4").fetchall()

    db.close()

    if movie is None:
        return render_template('movie.html', movie=None, error={"error": "Movie not found"}), 404

    if highest_rated_movies is None:
        return render_template('movie.html', movie=movie, highest_rated_movies=None, error={"error": "No highest rated movies found"}), 404

    return render_template('movie.html', movie=movie, highest_rated_movies=highest_rated_movies)

@app.get("/movies/<int:id>/remove_from_watchlist")
def remove_from_watchlist(id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE movies SET watch_later = 0 WHERE id = ?", (id,))
        conn.commit()
    except Exception as e:
        print(f"Error occurred while removing movie from watchlist: {e}")
        return "Error occurred while removing movie from watchlist", 500
    finally:
        conn.close()
    return redirect("/movies/watchlist")

@app.route("/movies/<int:id>/delete", methods=["DELETE", "POST"])
def delete_movie(id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        
        # 1. Remove from the watchlist table first (prevents foreign key errors)
        cursor.execute("DELETE FROM movies WHERE id = ?", (id,))
        
        conn.commit()
    except Exception as e:
        print(f"Error occurred while deleting movie: {e}")
        # Including 'e' in the return string helps you see the exact error in your browser if it fails
        return f"Error occurred while deleting movie: {e}", 500
    finally:
        conn.close()
        
    # Redirect back to your main movies list page
    return redirect("/")

if __name__ == '__main__':
    app.run(debug=True)
