import uvicorn

from .main import app

__all__ = ["app", "main"]


def main() -> None:
    """启动开发服务器（等价于 `uv run uvicorn ai_chat_assistant.main:app --reload`）。"""
    uvicorn.run("ai_chat_assistant.main:app", reload=True)
