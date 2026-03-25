from fastapi import FastAPI, HTTPException
from typing import Optional
import json
import os

app = FastAPI()

FILE_NAME = "users.json"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump([], f)

# Read users
def read_users():
    with open(FILE_NAME, "r") as f:
        return json.load(f)

# Write users
def write_users(users):
    with open(FILE_NAME, "w") as f:
        json.dump(users, f, indent=4)

# GET all users
@app.get("/users")
def get_users(search: Optional[str] = None, sort: Optional[str] = None, order: Optional[str] = "asc"):
    users = read_users()

    if search:
        users = [u for u in users if search.lower() in u["name"].lower()]

    if sort:
        reverse = True if order == "desc" else False
        users = sorted(users, key=lambda x: x.get(sort, ""), reverse=reverse)

    return users

# GET user by ID
@app.get("/users/{user_id}")
def get_user(user_id: int):
    users = read_users()
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

# CREATE user
@app.post("/users")
def create_user(user: dict):
    users = read_users()
    user["id"] = len(users) + 1
    users.append(user)
    write_users(users)
    return {"message": "User created", "user": user}

# UPDATE user
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: dict):
    users = read_users()
    for i, user in enumerate(users):
        if user["id"] == user_id:
            updated_user["id"] = user_id
            users[i] = updated_user
            write_users(users)
            return {"message": "User updated"}
    raise HTTPException(status_code=404, detail="User not found")

# DELETE user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    users = read_users()
    for i, user in enumerate(users):
        if user["id"] == user_id:
            users.pop(i)
            write_users(users)
            return {"message": "User deleted"}
    raise HTTPException(status_code=404, detail="User not found")