import google.generativeai as genai

API_KEY = "AIzaSyCXDugLyT1prQ4cx9JTxJ0uHNEYsGnAcQ4"  # Replace with your real key

genai.configure(api_key=API_KEY)

try:
    # You can change model name here — for example, to the newest available one
    model = genai.GenerativeModel('gemini-2.0-flash')
    response = model.generate_content("Test: Can you respond with 'Hello, Gemini!'?")
    print(response.text)
except Exception as e:
    print(f"Error: {str(e)}")
