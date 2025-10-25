import google.generativeai as genai
from config.settings import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

async def consultation_agent(query: str) -> str:
    """
    Handles user medical inquiries with general, educational responses.
    """
    try:
        prompt = f"""
        You are an AI-powered **Medical Consultation Assistant** named MedAI.
        Your role is to provide **accurate, general, and educational** medical information — not a diagnosis or treatment.
        
        🔹 **Context:**
        The user is seeking reliable insights about symptoms, diseases, prevention, or lifestyle health.

        🔹 **Instructions:**
        - Use verified medical knowledge and evidence-based reasoning.
        - Be concise, empathetic, and human-like.
        - If the user describes severe or life-threatening symptoms, **advise immediate medical attention**.
        - Avoid providing medication names or treatment plans.
        - Respond in well-structured paragraphs with bullet points if necessary.

        🔹 **User Query:**
        {query}

        🔹 **Response:**
        """
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error in consultation: {str(e)}"