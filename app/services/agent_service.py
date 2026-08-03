import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

class ResearchAgentService:
    def __init__(self):
        # 1. تهيئة محرك البحث Tavily
        self.search_tool = TavilySearchResults(max_results=3)

        # 2. تهيئة نموذج Groq الذكي والسريع جداً والمجاني
        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.3,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )

    def run_research(self, topic: str):
        try:
            # 1. جلب النتائج من الويب عبر تافيلي
            search_results = self.search_tool.invoke(topic)

            # 2. تجهيز البرومبت
            system_prompt = SystemMessage(
                content="You are an intelligent research and analysis agent. Your task is to analyze the provided web search data and generate a comprehensive, structured, and accurate report based on the user's topic. **CRITICAL RULE: You MUST reply in the exact same language in which the user wrote their topic (If the topic is in English, reply in English. If it is in Arabic, reply in Arabic).**"
            )
            
            user_message = HumanMessage(content=f"Research Topic: {topic}\n\nWeb Search Results:\n{search_results}")
            # 3. توليد الرد من نموذج لاما عبر جروق
            response = self.llm.invoke([system_prompt, user_message])

            return {"status": "success", "result": response.content}
        except Exception as e:
            return {"status": "error", "message": str(e)}