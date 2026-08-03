from pydantic import BaseModel

# هذا النموذج يحدد شكل البيانات التي يجب أن يرسلها المستخدم في الـ Request
class ResearchRequest(BaseModel):
    topic: str


# هذا النموذج يحدد شكل البيانات التي سترد من السيرفر للمستخدم
class ResearchResponse(BaseModel):
    status: str
    result: str