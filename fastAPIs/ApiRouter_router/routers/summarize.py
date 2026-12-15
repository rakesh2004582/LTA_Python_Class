from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(
    prefix="/summarize",
    tags=["Summarization"]
)


class SummarizeRequest(BaseModel):
    text: str


class SummarizeResponse(BaseModel):
    summary: str
    status: str


@router.post("/", response_model=SummarizeResponse)
async def summarize(request: SummarizeRequest):

    summary = request.text[:100]

    return {
        "summary": summary,
        "status": "success"
    }