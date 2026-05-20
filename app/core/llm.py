import os
from dotenv import load_dotenv
from google import genai
from config import Config

load_dotenv()

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
# Retrieve all available models
# print("--- List of Available Gemini Models ---")
# for model in _client.models.list():
#     # Filter only models that support content generation (generateContent)
#     if model.supported_actions and "generateContent" in model.supported_actions:
#         model_id = model.name 
        
#         print(f"Model name (use in model parameter): \"{model_id}\"")
#         print(f"Display name: {model.display_name}")
#         print(f"Description: {model.description}\n")
#         print("-" * 40)

def generate_reply(prompt: str) -> str:
  

    response = _client.models.generate_content( # type: ignore
        model=Config.MODEL_NAME, # Select a model that supports content generation based on the retrieved model list above
        contents=prompt
    )
    #TODO: error handling
    result = response.text if response.text else ""
    return result
