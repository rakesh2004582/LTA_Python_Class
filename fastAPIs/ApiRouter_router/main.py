from fastapi import FastAPI

from routers import users, chat, summarize

app = FastAPI(
    title="AI Engineering API",
    version="1.0.0"
)

# Register routers
app.include_router(users.router)
app.include_router(chat.router)
app.include_router(summarize.router)


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "UP",
        "version": "1.0"
    }