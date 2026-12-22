from ..schemas.chat import ChatResponse


def generate_reply(message: str) -> ChatResponse:
    """生成模拟回复。

    后续接入真实大模型 API 时，只需修改此函数内部实现，路由层与模型层无需改动。
    """
    return ChatResponse(reply=f"你输入的问题是：{message}", status="success")
