from fastapi import APIRouter

# Create a router
router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/")
async def get_users():
    return {
        "message": "All users"
    }


@router.get("/{user_id}")
async def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": "Virat"
    }


@router.post("/")
async def create_user(name: str):
    return {
        "message": "User created",
        "name": name
    }