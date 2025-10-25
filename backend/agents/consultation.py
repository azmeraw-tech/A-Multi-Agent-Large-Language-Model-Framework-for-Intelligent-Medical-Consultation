import google.generativeai as genai
from config.settings import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

async def consultation_agent(query: str) -> str:
    try:
        prompt = f"You are a medical consultant AI for educational purposes only. Provide general, non-diagnostic information. User query: {query}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error in consultation: {str(e)}"