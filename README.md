# BuyerForeSight Backend Assignment

## 🚀 Project Overview
This project is a User Management REST API built using FastAPI.  
It supports CRUD operations (Create, Read, Update, Delete) along with search and sorting functionality.

---

## 🛠 Tech Stack
- Python
- FastAPI
- Uvicorn
- JSON (for data storage)

---

## 📌 Features
- Create a new user
- Get all users
- Get user by ID
- Update user details
- Delete a user
- Search users by name
- Sort users by fields

---

## 📂 Project Structure

buyerforesight-backend/
│── main.py
│── users.json
│── README.md


---

## ▶️ How to Run the Project

1. Install dependencies:

pip install fastapi uvicorn


2. Run the server:

uvicorn main:app --reload


3. Open browser:

http://127.0.0.1:8000/docs


---

## 📷 API Endpoints

- GET /users → Get all users  
- GET /users/{id} → Get user by ID  
- POST /users → Create user  
- PUT /users/{id} → Update user  
- DELETE /users/{id} → Delete user  

---

## 👩‍💻 Author
Bhavana Seelam