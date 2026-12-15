
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="AI Summarization API",
    description="API for text summarization",
    version="1.0.0"
)


# 1. Request Model
class SummarizeRequest(BaseModel):
    text: str = Field(
        min_length=20,
        description="Text that needs to be summarized"
    )
    max_length: int = Field(
        default=100,
        gt=0,
        le=500,
        description="Maximum summary length"
    )
    language: str = Field(default="English")


# 2. Response Model
class SummarizeResponse(BaseModel):
    summary: str
    original_length: int
    summary_length: int
    language: str
    status: str


# 3. API Endpoint
@app.post(
    "/summarize",
    response_model=SummarizeResponse,
    tags=["Summarization"]
)
async def summarize(request: SummarizeRequest):

    # Demo summarization logic
    summary = request.text[:request.max_length]

    return SummarizeResponse(
        summary=summary,
        original_length=len(request.text),
        summary_length=len(summary),
        language=request.language,
        status="success"
    )
