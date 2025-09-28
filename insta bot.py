# pip install google-generativeai requests flask
import os
from google import genai   # per Gemini docs
# Configure Gemini API key (set as env var or replace)
genai.configure(api_key=os.environ.get("AIzaSyDiyjQlT43Slu02MO6qXUiH3H_dYDyGRH0"))

def generate_reply(prompt_text):
    # Gemini simple text generate example
    resp = genai.Client().models.generate_content(
        model="gemini-1.5-mini",    # ya available model, docs check karein
        contents=prompt_text
    )
    # resp object shape may vary — docs refer. Use resp.text / resp.generated_text etc.
    return getattr(resp, "text", str(resp))
