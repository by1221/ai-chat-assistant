def test_normal_text(client):
    """1. 正常文本：返回 200，且回复正确。"""
    resp = client.post("/chat", json={"message": "什么是RAG？"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["reply"] == "你输入的问题是：什么是RAG？"
    assert body["status"] == "success"


def test_empty_string(client):
    """2. 空字符串：返回 422。"""
    assert client.post("/chat", json={"message": ""}).status_code == 422


def test_whitespace_string(client):
    """3. 纯空格字符串：返回 422。"""
    assert client.post("/chat", json={"message": "   "}).status_code == 422


def test_missing_message(client):
    """4. 缺少 message 字段：返回 422。"""
    assert client.post("/chat", json={}).status_code == 422


def test_message_is_number(client):
    """5. message 为数字：返回 422。"""
    assert client.post("/chat", json={"message": 123}).status_code == 422


def test_message_too_long(client):
    """6. 超过 1000 个字符：返回 422。"""
    assert client.post("/chat", json={"message": "a" * 1001}).status_code == 422
