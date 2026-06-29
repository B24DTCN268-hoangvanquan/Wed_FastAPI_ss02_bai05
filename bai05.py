from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "author": "Nguyen Van A", "quantity": 12, "category": "Programming"},
    {"id": 2, "title": "FastAPI Beginner", "author": "Tran Thi B", "quantity": 3, "category": "Web Development"},
    {"id": 3, "title": "Clean Code", "author": "Robert C. Martin", "quantity": 5, "category": "Software Engineering"},
    {"id": 4, "title": "Database Design", "author": "Le Van C", "quantity": 0, "category": "Database"},
    {"id": 5, "title": "Web API Design", "author": "Pham Thi D", "quantity": 20, "category": "Architecture"},
    {"id": 6, "title": "Machine Learning", "author": "Andrew Ng", "quantity": 8, "category": "AI"},
    {"id": 7, "title": "Java Basic", "author": "Nguyen Van E", "quantity": 15, "category": "Programming"},
    {"id": 8, "title": "Spring Boot", "author": "Tran Van F", "quantity": 2, "category": "Web Development"}
]

@app.get("/books")
def get_books():
    return {"message": "Danh sách sách", "data": books}

@app.get("/books/detail")
def get_book_detail():
    return {"message": "Chi tiết sách", "data": books[0]}

@app.post("/books")
def add_book():
    return {"message": "Thêm sách mới thành công"}

@app.put("/books/update")
def update_book():
    return {"message": "Cập nhật sách thành công"}

@app.delete("/books/delete")
def delete_book():
    return {"message": "Xóa sách thành công"}

@app.get("/books/statistics")
def get_statistics():
    total = 0
    for book in books:
        total += book["quantity"]
    return {
        "message": "Thống kê sách",
        "total_quantity": total
    }
@app.get("/books/newest")
def get_newest_books():
    return {"message": "Danh sách sách mới nhất", "data": books[-2:]}

@app.get("/books/popular")
def get_popular_books():
    return {"message": "Danh sách sách phổ biến", "data": [books[2], books[5]]}
