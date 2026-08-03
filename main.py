from fastapi import FastAPI
from app.api.research_router import router as research_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(
    title="AI Research Agent API",
    description="سيرفر متكامل مبني بـ FastAPI و LangChain و Google Gemini للبحث وتحليل البيانات",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # يسمح لأي فرونت إند بالاتصال
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ربط الـ Router الرئيسي بالتطبيق
app.include_router(research_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to AI Research Agent API! Go to /docs for Swagger documentation."}