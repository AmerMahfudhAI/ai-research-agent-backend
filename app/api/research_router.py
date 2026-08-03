from fastapi import APIRouter, HTTPException
from app.models.schemas import ResearchRequest, ResearchResponse
from app.services.agent_service import ResearchAgentService

# إنشاء راوتر جديد لمجموعة مسارات البحث
router = APIRouter(prefix="/research", tags=["AI Research"])

# تهيئة خدمة الـ Agent
agent_service = ResearchAgentService()

@router.post("/", response_model=ResearchResponse)
def run_ai_research(request: ResearchRequest):
    """
    م نقطة نهاية (Endpoint) لتلقي موضوع البحث وتمريره للـ AI Agent
    """
    response = agent_service.run_research(request.topic)
    
    if response["status"] == "error":
        raise HTTPException(status_code=500, detail=response["message"])
        
    return ResearchResponse(
        status=response["status"],
        result=response["result"]
    )