from pydantic import BaseModel

class ConsultationRequest(BaseModel):
    query: str

class RecommendationRequest(BaseModel):
    symptoms: str
    location: str | None = None