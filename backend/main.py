from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agents.consultation import consultation_agent
from agents.recommendation import recommendation_agent
from models.request_models import ConsultationRequest, RecommendationRequest

app = FastAPI(title="Medical Agentic Framework")

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# Routes
@app.post("/consultation")
async def get_consultation(request: ConsultationRequest):
    return {"response": await consultation_agent(request.query)}

@app.post("/recommendation")
async def get_recommendation(request: RecommendationRequest):
    return {"recommendations": await recommendation_agent(request.symptoms, request.location)}