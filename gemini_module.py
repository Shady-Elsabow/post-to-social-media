import os
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image

load_dotenv()

class Gemini:
    def __init__(self, model_name="gemini-2.5-flash"):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name)

    def chat(self, prompt, images=None):
        parts = [prompt]

        if images:
            for image_path in images:
                img = Image.open(image_path)
                parts.append(img)

        response = self.model.generate_content(parts)
        return response.text
