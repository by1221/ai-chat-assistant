from fastapi import FastAPI

from .routers.chat import router as chat_router

app = FastAPI(title="AI Chat Assistant")


@app.get("/")
async def root():
    return {"message": "Hello AI Assistant"}


@app.get("/health")
async def health_check():
    return {"status": "ok"}


app.include_router(chat_router)
