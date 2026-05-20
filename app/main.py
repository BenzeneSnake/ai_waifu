from fastapi import FastAPI

from app.core.emotion import EmotionState
from app.core.llm import generate_reply
from app.core.memory import MemoryStore
from app.core.prompt import build_prompt
from app.models.shema import ChatRequest

app = FastAPI(title="AI Waifu API")

memory = MemoryStore()
emotion_state = EmotionState()

# for testing purposes only, remove this in production
# @app.get("/")
# def index():
#     return {"message": "Hello World!"}
    
# 聊天
@app.post("/chat")
async def chat(req: ChatRequest) -> dict[str, str | dict[str, int | str]]:
    user_input = req.message
    # 1. Update emotion (simple rule-based version) 更新情緒
    emotion_state.update(user_input)
    # 2. Store user message into memory 記憶寫入
    memory.add_memory("user", user_input)

    # 3. Retrieve recent memory context 取 memory context
    mem = memory.get_recent_memory()
    # 4. Build prompt 建 prompt
    prompt = build_prompt(
        user_input=user_input,
        memory=mem,
        emotion=emotion_state.state()
    )
    # 5. Generate LLM response LLM 回應
    # Reply language is set to match the user's input language. For details, see prompt.py
    reply = generate_reply(prompt)
    # 6. Store AI response into memory
    memory.add_memory("ai", reply)

    return {
        "reply": reply,
        "emotion": emotion_state.state()
    }