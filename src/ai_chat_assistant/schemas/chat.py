from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    """POST /chat 的请求体。"""

    message: str = Field(min_length=1, max_length=1000)
    username: str = Field(default="用户", min_length=1, max_length=20)

    @field_validator("message", "username", mode="before")
    @classmethod
    def strip_whitespace(cls, value: object) -> object:
        """去首尾空白后再交给长度约束校验；非字符串原样返回，由 Pydantic 做类型校验。"""
        return value.strip() if isinstance(value, str) else value


class ChatResponse(BaseModel):
    """POST /chat 的响应体。"""

    reply: str
    status: str
