# 401 - Unauthorized
#       Authentication required hai ya fail hui.
#
# 403 - Forbidden
#       User ko resource access karne ki permission nahi hai.
#
# 404 - Not Found
#       Requested resource nahi mila.
#
# 409 - Conflict
#       Request existing data ke saath conflict karti hai.
#
# 422 - Unprocessable Content
#       FastAPI/Pydantic validation fail hone par commonly return karta hai.
#
# 500 - Internal Server Error
#       Server ke andar unexpected error aaya.
#
# NOTE:
# Status code batata hai ki HTTP request ka result kya raha.


# ============================================================
# 19. IMPLEMENTING HTTP STATUS CODE
# ============================================================
# Route decorator me status_code set kar sakte hain.
#
# Example:
# @app.post("/books/create_book", status_code=201)
#
# Iska matlab successful book creation par 201 response milega.
#
# @app.delete("/books/{book_id}", status_code=204)
#
# Iska matlab successful deletion par 204 response milega.
#
# Is file me POST, PUT, DELETE aur GET routes me status codes set hain.


# ============================================================
# 20. EXPLICIT STATUS CODE RESPONSES
# ============================================================
# HTTPException ka use manually error response bhejne ke liye hota hai.
#
# Example:
#
# raise HTTPException(
#     status_code=404,
#     detail="Book not found"
# )
#
# Isse current request stop ho jaati hai aur client ko error response milta hai.
#
# Is file me:
# - Book nahi milne par 404
# - Duplicate ID hone par 409
# - Successful create par 201
# - Successful delete par 204


# ============================================================
# 21. TESTING IN SWAGGER UI
# ============================================================
# Browser me open karo:
# http://127.0.0.1:8000/docs
#
# Testing order:
#
# 1. GET    /books
# 2. GET    /books/rating?rating=5
# 3. GET    /books/1
# 4. POST   /books/create_book
# 5. PUT    /books/1
# 6. DELETE /books/1
# 7. GET    /books/validate/2
# 8. GET    /search-books?rating=4
# 9. GET    /books/author?author=Aakash
#
#
# POST example JSON:
#
# {
#     "id": 4,
#     "title": "Python Advanced",
#     "author": "Aakash",
#     "description": "Learn Advanced Python",
#     "rating": 5
# }
#
#
# PUT example JSON:
#
# {
#     "rating": 4
# }
#
#
# VALIDATION PRACTICE:
# 1. Rating me 0 bhejo.
# 2. Rating me 6 bhejo.
# 3. Title me 2 characters bhejo.
# 4. POST JSON me extra field "price" bhejo.
# 5. Book ID me -1 bhejo.
#
# Observe karo ki validation fail hone par FastAPI kya response deta hai.


# ============================================================
# END OF BOOKS2 API REVISION
# ============================================================
