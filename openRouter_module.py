import os
from dotenv import load_dotenv
import requests

load_dotenv()

class OpenRouter:
    def __init__(self):
        self.api_key = os.getenv("OPEN_ROUTER_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1"

    def chat(self, model, messages):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {"model": model, "messages": messages}
        response = requests.post(f"{self.base_url}/chat/completions", json=payload, headers=headers)
        return response.json()
