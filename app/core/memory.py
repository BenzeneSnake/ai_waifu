from collections import deque
from typing import Dict, Deque


class MemoryStore:
    memory: Deque[Dict[str, str]]

    def __init__(self):
        self.memory = deque(maxlen=20)

    def add_memory(self, role: str, text: str):
        self.memory.append({"role": role, "text": text})
    def get_recent_memory(self) -> str:
        return "\n".join([f"{m['role']}: {m['text']}" for m in self.memory])