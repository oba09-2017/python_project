import sqlite3

DB_NAME = "quiz_master.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Table 1: categories
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            description TEXT NOT NULL
        )
    """)

    # Table 2: questions
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            option_a TEXT NOT NULL,
            option_b TEXT NOT NULL,
            option_c TEXT NOT NULL,
            option_d TEXT NOT NULL,
            correct_answer TEXT NOT NULL CHECK (correct_answer IN ('A', 'B', 'C', 'D')),
            FOREIGN KEY (category_id) REFERENCES categories (id)
        )
    """)

    # Seed data only if categories table is empty
    cursor.execute("SELECT COUNT(*) FROM categories")
    if cursor.fetchone()[0] == 0:
        categories = [
            ("Mathematics", "Test your maths skills."),
            ("Science", "Test your science knowledge."),
            ("Geography", "Test your knowledge of the world."),
            ("General Knowledge", "A mix of everyday trivia and facts."),
            ("Computer Programming", "Fundamentals of coding and logic."),
        ]
        cursor.executemany(
            "INSERT INTO categories (name, description) VALUES (?, ?)",
            categories,
        )

        # Fetch inserted category IDs
        category_ids = {
            row["name"]: row["id"]
            for row in cursor.execute("SELECT id, name FROM categories").fetchall()
        }

        questions = [
            # Mathematics
            (category_ids["Mathematics"], "What is 5 + 5?", "8", "10", "12", "15", "B"),
            (category_ids["Mathematics"], "What is 4 × 3?", "7", "10", "12", "15", "C"),
            (category_ids["Mathematics"], "What is 5 × 4?", "10", "15", "20", "25", "C"),
            (category_ids["Mathematics"], "What is 36 ÷ 6?", "4", "6", "8", "9", "B"),
            (category_ids["Mathematics"], "What is the square root of 81?", "7", "8", "9", "10", "C"),

            # Science
            (category_ids["Science"], "Which planet is closest to the Sun?", "Earth", "Mars", "Mercury", "Venus", "C"),
            (category_ids["Science"], "What gas do plants absorb from the air?", "Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen", "C"),
            (category_ids["Science"], "What is the chemical symbol for water?", "O2", "H2O", "CO2", "NaCl", "B"),
            (category_ids["Science"], "Which organ pumps blood through the human body?", "Lungs", "Brain", "Heart", "Liver", "C"),
            (category_ids["Science"], "What force pulls objects toward Earth?", "Magnetism", "Friction", "Gravity", "Inertia", "C"),

            # Geography
            (category_ids["Geography"], "What is the capital of France?", "Berlin", "Madrid", "Rome", "Paris", "D"),
            (category_ids["Geography"], "Which is the largest ocean on Earth?", "Atlantic", "Indian", "Pacific", "Arctic", "C"),
            (category_ids["Geography"], "On which continent is Egypt located?", "Asia", "Africa", "Europe", "South America", "B"),
            (category_ids["Geography"], "Which river flows through London?", "Seine", "Danube", "Thames", "Nile", "C"),
            (category_ids["Geography"], "What is the largest desert in the world?", "Sahara", "Antarctic", "Gobi", "Arabian", "B"),

            # General Knowledge
            (category_ids["General Knowledge"], "How many days are in a leap year?", "364", "365", "366", "367", "C"),
            (category_ids["General Knowledge"], "Which color is NOT in the primary colors of light?", "Red", "Green", "Blue", "Yellow", "D"),
            (category_ids["General Knowledge"], "Who wrote 'Romeo and Juliet'?", "Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain", "B"),
            (category_ids["General Knowledge"], "How many continents are there on Earth?", "5", "6", "7", "8", "C"),
            (category_ids["General Knowledge"], "What is the hardest natural substance?", "Gold", "Iron", "Diamond", "Quartz", "C"),

            # Computer Programming
            (category_ids["Computer Programming"], "Which language is used with Flask?", "Java", "Python", "Ruby", "C#", "B"),
            (category_ids["Computer Programming"], "What does HTML stand for?", "HyperText Markup Language", "HighTech Machine Language", "HyperTool Multi Language", "HomeText Markup Logic", "A"),
            (category_ids["Computer Programming"], "Which symbol starts a comment in Python?", "//", "/*", "#", "--", "C"),
            (category_ids["Computer Programming"], "What data type stores True or False?", "String", "Integer", "Float", "Boolean", "D"),
            (category_ids["Computer Programming"], "Which SQL keyword retrieves data from a table?", "GET", "SELECT", "FETCH", "PULL", "B"),
        ]

        cursor.executemany(
            """
            INSERT INTO questions
                (category_id, question, option_a, option_b, option_c, option_d, correct_answer)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            questions,
        )

    conn.commit()
    conn.close()


def get_all_categories():
    conn = get_connection()
    categories = conn.execute(
        "SELECT id, name, description FROM categories ORDER BY id"
    ).fetchall()
    conn.close()
    return categories


def get_category_by_id(category_id):
    conn = get_connection()
    category = conn.execute(
        "SELECT id, name, description FROM categories WHERE id = ?",
        (category_id,),
    ).fetchone()
    conn.close()
    return category


def get_questions_by_category(category_id):
    conn = get_connection()
    questions = conn.execute(
        """
        SELECT id, category_id, question, option_a, option_b, option_c, option_d, correct_answer
        FROM questions
        WHERE category_id = ?
        ORDER BY id
        """,
        (category_id,),
    ).fetchall()
    conn.close()
    return questions


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")