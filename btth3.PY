from fastapi import FastAPI, HTTPException

app = FastAPI()
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "is_available" : True,
        "year": 2022
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "is_available" : True,
        "year": 2021
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "is_available" : True,
        "year": 2020
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "is_available" : True,
        "year": 2008
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "is_available" : True,
        "year": 2019
    }
]
@app.get("/books/statistics")
def statistics():
    total_books = len(books)
    available_books = 0
    borrowed_books = 0
    for book in books:
        if book["is_available"] == True:
            available_books += 1
        else:
            borrowed_books += 1
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }
@app.get("/books/categories")
def categories():
    categories = []
    for book in books:
        if book["category"] not in categories:
            categories.append(book["category"])
    return {"categories": categories}
@app.get("/books/latest")
def latest_book():
    if len(books) == 0:
        return {"message": "No books available"}
    latest = books[0]
    for book in books:
        if book["year"] > latest["year"]:
            latest = book
    return latest
