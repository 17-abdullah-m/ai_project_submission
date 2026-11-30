
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from itertools import count

app = FastAPI(
    title="User Management API",
    description="A simple CRUD API built with FastAPI",
    version="1.0.0"
)


# 1. User data validation
class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=1, le=120)


class User(UserCreate):
    id: int


# 2. Temporary database
users = {
    1: User(id=1, name="Ali", age=20),
    2: User(id=2, name="Abdullah", age=22),
}

user_ids = count(start=3)


# 3. Home route
@app.get("/")
def home():
    return {"message": "Welcome to User Management API"}


# 4. Get all users + search
@app.get("/users", response_model=list[User])
def get_users(search: str | None = None):
    result = list(users.values())

    if search:
        result = [
            user for user in result
            if search.lower() in user.name.lower()
        ]

    return result


# 5. Get single user
@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return users[user_id]


# 6. Create new user
@app.post("/users", response_model=User, status_code=201)
def create_user(user: UserCreate):
    new_user = User(
        id=next(user_ids),
        **user.model_dump()
    )

    users[new_user.id] = new_user
    return new_user


# 7. Update existing user
@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, user: UserCreate):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    updated_user = User(
        id=user_id,
        **user.model_dump()
    )

    users[user_id] = updated_user
    return updated_user


# 8. Delete user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    del users[user_id]

    return {"message": "User deleted successfully"}
