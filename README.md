# Medical Agentic Framework: AI-Powered Medical Consultation and Doctor Recommendation

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.120.0-orange)](https://fastapi.tiangolo.com/)
[![Gemini API](https://img.shields.io/badge/Google_Gemini_API-1.5-flash-yellow)](https://ai.google.dev/)
[![Chroma DB](https://img.shields.io/badge/Chroma-DB-purple)](https://www.trychroma.com/)

## Overview

This is an **educational prototype** implementing a multi-agent Large Language Model (LLM) framework for simulated medical consultations, doctor recommendations, and (future) appointment scheduling. It leverages:
- **Gemini API** for agentic reasoning (consultation and recommendation generation).
- **Chroma DB** with Retrieval-Augmented Generation (RAG) for doctor profile matching.
- **FastAPI** for the backend API.
- **Simple HTML/JS** for the frontend.

The system simulates:
- **Consultation Agent**: Provides general, educational health information via chat-like queries.
- **Recommendation Agent**: Matches symptoms to doctor profiles using vector embeddings and Gemini for personalized suggestions.

**⚠️ IMPORTANT DISCLAIMER**: This project is for **learning purposes only**. It is **NOT** a substitute for professional medical advice, diagnosis, or treatment. All responses are AI-generated and may contain inaccuracies or hallucinations. Always consult licensed healthcare professionals for real medical needs. Do not deploy in production without ethical review, regulatory compliance (e.g., HIPAA), and human oversight.

## Features
- **Multi-Agent Design**: Modular agents for consultation (direct LLM) and recommendation (RAG + LLM).
- **RAG Integration**: Doctor profiles stored in Chroma DB with SentenceTransformer embeddings for semantic search.
- **RESTful API**: FastAPI endpoints for easy integration and testing.
- **Simple UI**: Browser-based frontend for interactive demos.
- **Extensible**: Easy to add agents (e.g., scheduling) or integrate with real EHR systems.

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Frontend      │     │   Backend API    │     │   External      │
│ (HTML/JS)       │◄──► │ (FastAPI)        │◄──► │   Services      │
│ - Consultation  │     │ - /consultation  │     │ - Gemini API    │
│   Form          │     │ - /recommendation│     │ - Chroma DB     │
│ - Recommendation│     │ Agents:          │     │ (Embeddings)    │
│   Form          │     │   - Consultation │     │                 │
└─────────────────┘     │   - Recommendation│     │                 │
                        │ DB Utils:        │     │                 │
                        │   - Chroma Init  │     └─────────────────┘
                        │   - Query Docs   │
                        └──────────────────┘
```

- **Agents**: Python functions using Gemini for generation.
- **RAG Flow**: Embed doctor bios → Query Chroma → Augment Gemini prompt.
- **Data**: Sample doctor profiles in `db/data/doctors.json`.

## Prerequisites
- Python 3.8+.
- Git (for cloning the repo).
- A valid **Gemini API key** from [Google AI Studio](https://aistudio.google.com/) (free tier available, but check quotas).

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/azmeraw-tech/A-Multi-Agent-Large-Language-Model-Framework-for-Intelligent-Medical-Consultation.git
cd medical-agentic-framework
```

### 2. Create and Activate Virtual Environment
```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate
# Or Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
# Update requirements.txt to pin NumPy for compatibility
echo "numpy==1.26.4" >> requirements.txt

pip install -r requirements.txt
```

### 4. Configure Gemini API Key
- **Recommended: Environment Variable** (secure):
  ```bash
  export GEMINI_API_KEY="your-valid-api-key-here"
  ```
  Add to `~/.zshrc` or `~/.bashrc` for persistence.

- **Alternative: Hardcode in Code** (for testing only):
  Edit `config/settings.py`:
  ```python
  import os
  GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-valid-api-key-here")
  ```

### 5. Initialize Data
- Ensure `db/data/doctors.json` exists with sample profiles (create if missing):
  ```json
  [
    {
      "id": "doc1",
      "name": "Dr. Alice Smith",
      "specialty": "Cardiology",
      "experience": "15 years",
      "location": "New York",
      "bio": "Expert in heart diseases and preventive care."
    },
    {
      "id": "doc2",
      "name": "Dr. Bob Johnson",
      "specialty": "Pediatrics",
      "experience": "10 years",
      "location": "Los Angeles",
      "bio": "Specializes in child health and vaccinations."
    },
    {
      "id": "doc3",
      "name": "Dr. Carol Lee",
      "specialty": "Neurology",
      "experience": "20 years",
      "location": "Chicago",
      "bio": "Focuses on brain disorders and migraines."
    }
  ]
  ```
- The Chroma DB will auto-initialize on startup.

## Usage

### 1. Run the Backend
```bash
# From backend/ directory
./venv/bin/python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
- Access API docs: [http://localhost:8000/docs](http://localhost:8000/docs)
- Test endpoints (e.g., via curl):
  ```bash
  curl -X POST "http://localhost:8000/consultation" \
    -H "Content-Type: application/json" \
    -d '{"query": "What are flu symptoms?"}'

  curl -X POST "http://localhost:8000/recommendation" \
    -H "Content-Type: application/json" \
    -d '{"symptoms": "chest pain", "location": "New York"}'
  ```

### 2. Run the Frontend
```bash
# From frontend/ directory (new terminal)
python3 -m http.server 8080
```
- Open [http://localhost:8080](http://localhost:8080) in your browser.
- Use the forms for consultation queries and doctor recommendations.

### 3. Example Outputs
- **Consultation**: "Flu symptoms include fever, cough, and fatigue. This is general info—see a doctor!"
- **Recommendation**: "For chest pain in New York, recommend Dr. Alice Smith (Cardiology)."

## File Structure
```
medical-agentic-framework/
├── backend/
│   ├── main.py                 # FastAPI app & routes
│   ├── agents/
│   │   ├── consultation.py     # LLM-based consultation agent
│   │   └── recommendation.py   # RAG-based recommendation agent
│   ├── db/
│   │   ├── chroma_utils.py     # Chroma DB init & queries
│   │   └── data/
│   │       └── doctors.json    # Sample doctor profiles
│   ├── models/
│   │   └── request_models.py   # Pydantic request schemas
│   ├── config/
│   │   └── settings.py         # API keys & config
│   └── requirements.txt        # Dependencies
├── frontend/
│   ├── index.html              # Main UI
│   └── static/
│       ├── css/style.css       # Basic styling
│       └── js/main.js          # API calls
└── README.md                   # This file
```

## Troubleshooting
- **API Key Invalid**: Verify key in Google AI Studio; test with `test_gemini.py` (create as per previous instructions).
- **NumPy Error**: Ensure `numpy==1.26.4` in `requirements.txt`; reinstall deps.
- **ModuleNotFoundError**: Reactivate venv; run with `./venv/bin/python3 -m uvicorn ...`.
- **CORS Errors**: Update `allow_origins` in `main.py` to include your frontend URL.
- **Chroma DB Issues**: Delete Chroma data dir (`~/.chroma/`) and restart.
- **Rate Limits**: Gemini free tier has quotas; upgrade for production.

## Future Enhancements
- **Scheduling Agent**: Integrate Google Calendar API for bookings.
- **Advanced RAG**: Add medical knowledge graphs (e.g., UMLS) or larger datasets.
- **Multi-Agent Orchestration**: Use LangChain/AutoGen for collaborative agents.
- **Security**: Add auth (JWT), input validation, and logging.
- **Deployment**: Dockerize; deploy to Vercel/Heroku for frontend, Render for backend.
- **Evaluation**: Add metrics (e.g., BLEU for responses) and unit tests.


## License
MIT License. 
