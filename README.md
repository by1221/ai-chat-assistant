# AI Chat Assistant

一个用于学习 FastAPI 的对话接口后端项目。当前提供模拟 AI 回复的 `/chat` 接口，后续可平滑替换为真实大模型 API。

## 技术栈

- Python 3.12
- FastAPI（含 Uvicorn）
- Pydantic v2（请求/响应校验）
- uv（依赖与虚拟环境管理）
- pytest + httpx（测试）
- ruff（代码检查）

## 功能

| 方法 | 路径      | 说明                     |
|------|-----------|--------------------------|
| GET  | `/`       | 欢迎信息                 |
| GET  | `/health` | 健康检查                 |
| POST | `/chat`   | 提交消息，返回模拟 AI 回复 |

### POST /chat

请求体：

```json
{ "message": "什么是RAG？" }
```

校验规则：`message` 必须为字符串，去除首尾空白后长度为 1~1000 个字符。

响应体：

```json
{ "reply": "你输入的问题是：什么是RAG？", "status": "success" }
```

## 项目结构

```
ai-chat-assistant/
├── pyproject.toml                 # 依赖声明与工具配置
├── src/ai_chat_assistant/
│   ├── __init__.py                # 包入口，导出 app 与启动函数
│   ├── main.py                    # FastAPI 应用实例，注册路由
│   ├── routers/                   # 路由层：APIRouter，负责 HTTP 收发
│   │   └── chat.py
│   ├── schemas/                   # 模型层：Pydantic 模型与校验
│   │   └── chat.py
│   └── services/                  # 业务层：核心逻辑（与 HTTP 无关）
│       └── chat.py
└── tests/                         # 测试
    ├── conftest.py
    └── test_chat.py
```

分层说明：路由层只做收发、模型层只做校验、业务层只做逻辑。接入真实大模型时只需修改 `services/chat.py`。

## 快速开始

```bash
# 1. 同步依赖
uv sync

# 2. 启动开发服务器
uv run uvicorn ai_chat_assistant.main:app --reload

# 或使用控制台脚本
uv run ai-chat-assistant
```

启动后访问：

- API 文档：http://127.0.0.1:8000/docs
- 健康检查：http://127.0.0.1:8000/health

## 运行测试与代码检查

```bash
uv run pytest -v
uv run ruff check .
```

## 路线图

- [ ] 接入真实大模型 API（替换 `services/chat.py` 中的模拟逻辑）
- [ ] 加入配置管理（如通过 `.env` 读取 API Key）
