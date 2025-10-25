from db.chroma_utils import query_doctors
import google.generativeai as genai
from config.settings import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

async def recommendation_agent(symptoms: str, location: str = None) -> str:
    try:
        # Retrieve similar doctors
        query_text = f"Symptoms: {symptoms}. Location: {location or 'any'}"
        results = query_doctors(query_text)
        
        # Augment prompt with retrieved data
        retrieved_docs = "\n".join([doc['document'] for doc in results])
        prompt = f"Based on symptoms '{symptoms}', recommend doctors (educational only):\n{retrieved_docs}\nProvide names, specialties, and why they match."
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error in recommendation: {str(e)}"