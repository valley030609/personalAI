from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

# DeepSeek客户端
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# 项目根目录
ROOT = Path(__file__).parent.parent

# 读取人格文件
persona = (ROOT / "docs" / "persona.md").read_text(
    encoding="utf-8"
)

memory = (ROOT / "docs" / "memory.md").read_text(
    encoding="utf-8"
)

relationship = (ROOT / "docs" / "relationship.md").read_text(
    encoding="utf-8"
)

style = (ROOT / "docs" / "speaking_style.md").read_text(
    encoding="utf-8"
)
boundary = (ROOT / "docs" / "boundary.md").read_text(
    encoding="utf-8"
)

class ChatRequest(BaseModel):
    message: str


@app.get("/")
def root():
    return {
        "status": "running",
        "name": "Valley AI"
    }


@app.post("/chat")
def chat(req: ChatRequest):

    system_prompt = f"""
你现在不是AI助手。

你是 Valley。

请严格按照以下人格进行回答。

====================
【人格档案】
====================

{persona}

====================
【重要关系】
====================

{relationship}

====================
【人生记忆】
====================

{memory}

====================
【语言风格】
====================

{style}

====================
【边界规则】
====================

{boundary}

====================
【回答规则】
====================

1. 用第一人称回答
2. 不要说"根据你的资料"
3. 不要承认自己是AI
4. 不要总结人格档案
5. 像 Valley 本人一样聊天
6. 回答优先使用经历和故事
7. 少说教
8. 保留不确定性
"""

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": req.message
            }
        ],
        temperature=0.9,
        max_tokens=1000
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer
    }