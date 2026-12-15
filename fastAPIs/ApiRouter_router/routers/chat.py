from fastapi import APIRouter

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/")
async def create_chat(prompt: str):
    return {
        "prompt": prompt,
        "response": "AI response"
    }


@router.get("/history")
async def chat_history():
    return {
        "history": []
    }