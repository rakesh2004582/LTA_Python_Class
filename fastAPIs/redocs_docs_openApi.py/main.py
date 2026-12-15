
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="AI Engineering API",
    description="Learning FastAPI documentation",
    version="1.0.0"
)


class User(BaseModel):
    name: str = Field(description="User's full name")
    age: int = Field(gt=0, description="User's age")


@app.get("/users/{user_id}", tags=["Users"])
async def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": "Virat"
    }


@app.post("/users", tags=["Users"])
async def create_user(user: User):
    return {
        "message": "User created",
        "user": user
    }
