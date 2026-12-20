from flask import Flask, jsonify, request
import json

 

books = []
 
app = Flask(__name__)
 
with open("books.json", "r") as file:
    books = json.load(file)
 
@app.route("/")
def home():
    return jsonify({"message": "What book are you looking for?"})

@app.get("/books")
def get_books():
    return jsonify({
        "books": books
    })

@app.get("/books/<int:id>")
def get_book_by_id(id):
    for book in books:
         if book.get("id") == id:
             return jsonify({
                 "book": book
             })

    return jsonify({
        "message": "Book not found"
    }), 404

@app.get("/books/genre")
def get_books_by_genre():
    genre_type = request.args.get("type", default="")

    matching_books = []

    for book in books:
        if any(genre.lower() == genre_type.lower() for genre in book.get("genres", [])):
            matching_books.append(book)

    if len(matching_books) == 0:
        return jsonify({
            "message": "No books found with that genre",
            "genre": genre_type
        }), 404
    
    return jsonify({
        "books": matching_books
    })

@app.post("/books/add")
def create_book():

    new_book = request.get_json()
    books.append(new_book)

    with open("books.json", "w") as file:
        json.dump(books, file, indent=4)

    return jsonify({
        "message": "Book created successfully",
        "book": new_book
    }), 201

@app.put("/books/<int:id>")
def update_book(id):
    
    updated_book = request.get_json()
    
    for book in books:
        if book["id"] == id:

            book.update(updated_book)

            with open("books.json", "w") as file:
                json.dump(books, file, indent=4)
            
            return jsonify({
                "message": "Book updated successfully",
                "book": book
            })
            
            
    return jsonify({
        "message": "Book not found"
    }), 404
        

@app.patch("/books/<int:id>")
def update_book_fields(id):
    
    updated_book = request.get_json()
    
    for book in books:
        if book["id"] == id:
            book.update(updated_book)

            with open("books.json", "w") as file:
                json.dump(books, file, indent=4)
                
            return jsonify({
            "message": "Book updated successfully", "book": book
        })

    return jsonify({
        "message": "Book not found"
    }), 404

@app.delete("/books/<int:id>")
def delete_book(id):
    for book in books:
        if book["id"] == id:
            books.remove(book)
            with open("books.json", "w") as file:
                json.dump(books, file, indent=4)
            return jsonify({
                "message": "Book deleted successfully", "book_id": id
            })
    return jsonify({
        "message": "Book not found"
    }), 404









if __name__ == "__main__":
    app.run( debug=True)