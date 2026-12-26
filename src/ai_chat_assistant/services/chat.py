from ..schemas.chat import ChatResponse


def generate_reply(message: str, username: str) -> ChatResponse:
    """根据用户名和消息生成个性化模拟回复。"""
    return ChatResponse(
        reply=f"你好，{username}！你输入的问题是：{message}", status="success"
    )
