# 📝 Blog API Backend (FastAPI)

A secure and modular **Blog Backend API** built with **FastAPI**, SQLAlchemy, JWT Authentication, and a clean repository–router architecture.  
The project supports user authentication, user management, and full CRUD operations for blog posts.

---

## 🚀 Features

### 🔐 Authentication & Authorization
- JWT-based authentication using OAuth2.
- Secure password hashing with bcrypt.
- Protected routes accessible only to logged-in users.
- Blog ownership validation (only authors can update/delete their posts).

### 🗄️ Database
- SQLite database using SQLAlchemy ORM.
- Separate models (`model.py`) and schema validation using Pydantic (`schemas.py`).

### 📦 Modular Architecture
```
main.py
├── routers/
│   ├── blog.py → Blog routes
│   ├── user.py → User registration & fetch
│   └── authentication.py → Login & token generation
│
├── repository/
│   └── blog.py → CRUD logic (Service layer)
│
├── database.py → DB connection
├── oauth2.py → Token verification & current user
├── hashing.py → Password hashing utilities
└── schemas.py → Request/response schemas
```

### ✍️ Blog CRUD Operations
- Create blog post  
- Read all blogs / single blog  
- Update existing blog  
- Delete blog  
- Ownership-based authorization

### 👤 User Management
- Register new users  
- Fetch user details  
- Link blogs to authenticated users  

---

## 🛠️ Tech Stack
- **FastAPI**
- **Python**
- **SQLAlchemy**
- **Pydantic**
- **OAuth2 + JWT**
- **SQLite**
- **Bcrypt**

---

## ▶️ How to Run

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### ▶️ Start the server
Run this from the project root (NOT inside the blog folder):

```bash
uvicorn blog.main:app --reload
```

### 3️⃣ Open Swagger UI
Visit:
```
http://127.0.0.1:8000/docs
```

---

## 📦 Project Highlights
- Clean separation of routers, repository logic, and database models.
- Secure JWT authentication with token validation.
- Fully scalable structure suitable for production.

---

## 📜 License
© 2025 Ankur Jaipuria. All rights reserved.

This project is proprietary and confidential.
Unauthorized copying, reproduction, modification, distribution,
or use of this code, in whole or in part, is strictly prohibited
without explicit written permission from the author.


---

## ⭐ If you like the project, give it a star on GitHub!
