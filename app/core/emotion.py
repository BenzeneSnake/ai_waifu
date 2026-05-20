class EmotionState:
    affection: int
    mood: str

    def __init__(self):
        self.affection = 50
        self.mood = "neutral"

    def update(self, user_input: str):
        text = user_input.lower()

        if "愛" in text or "喜歡" in text:
            self.affection += 5
            self.mood = "shy"

        elif "不理" in text or "煩" in text:
            self.affection -= 3
            self.mood = "annoyed"

        elif "晚安" in text:
            self.affection += 2
            self.mood = "soft"

        else:
            self.mood = "neutral"

    def state(self)-> dict[str, int | str]:
        return {
            "affection": self.affection,
            "mood": self.mood
        }

#TODO: Implement a more advanced emotion analyzer using LLM in the future, for now we use a simple rule-based version in EmotionState.update()
# def analyze_emotion(user_input: str, current_affection: int, current_mood: str):
#     prompt = f"""
# 你是一個情緒分析器，負責分析「使用者對虛擬角色說的話」。

# 請根據語意判斷情緒變化，不要用關鍵字判斷，要理解語境。

# 目前狀態：
# affection = {current_affection}
# mood = {current_mood}

# 使用者說：
# {user_input}

# 請輸出 JSON 格式（只能 JSON）：

# {{
#   "affection_delta": -10~10之間的整數,
#   "mood": "neutral | happy | shy | annoyed | sad | soft | excited",
#   "reason": "簡短原因"
# }}
# """