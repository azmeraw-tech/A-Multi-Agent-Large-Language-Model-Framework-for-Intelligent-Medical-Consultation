from db.chroma_utils import query_doctors
import google.generativeai as genai
from config.settings import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

async def recommendation_agent(symptoms: str, location: str = None) -> str:
    """
    Suggests doctors or specialists based on user symptoms and optional location.
    """
    try:
        query_text = f"Symptoms: {symptoms}. Location: {location or 'any'}"
        results = query_doctors(query_text)
        retrieved_docs = "\n".join([doc['document'] for doc in results])

        prompt = f"""
        You are a **Medical Recommendation AI Agent**. 
        The user described the following symptoms: "{symptoms}" 
        and location preference: "{location or 'any'}".

        🔹 **Your Task:**
        - Recommend a few (3–5) relevant **medical specialists or doctors** based on the given symptoms.
        - Include their **specialty**, **location**, and a short explanation of why they’re suitable.
        - Use the database information below as reference.
        - If there’s no perfect match, suggest **specialty types** instead of individuals.

        🔹 **Retrieved Doctor Information:**
        {retrieved_docs}

        🔹 **Response Format:**
        1️⃣ Doctor/Specialty Name  
        🩺 Specialty  
        📍 Location  
        💬 Reason for recommendation

        End with a disclaimer reminding users to consult a real healthcare provider for confirmation.
        """
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error in recommendation: {str(e)}"
