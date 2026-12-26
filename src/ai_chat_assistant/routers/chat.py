from fastapi import APIRouter

from ..schemas.chat import ChatRequest, ChatResponse
from ..services.chat import generate_reply

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """接收用户消息，返回模拟 AI 回复。"""
    return generate_reply(username=request.username, message=request.message)
