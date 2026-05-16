import os
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
# from langchain_openai import ChatOpenAI
# from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
import uvicorn

app = FastAPI(title="AI Manual Testing Assistant API", version="1.0.0")

# Models
class RequirementPayload(BaseModel):
    text: str
    context: Optional[str] = "General web application"

class TestCaseResponse(BaseModel):
    exploratory_charters: List[str]
    edge_cases: List[str]
    negative_cases: List[str]
    matrix_recommendations: List[str]
    risk_factors: List[str]
    predicted_defect_areas: List[str]

class ChatPayload(BaseModel):
    message: str
    history: List[dict] = []



OPENAI_API_KEY = "Replace with your OpenAI API key" #Replace with your OpenAI API key
os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

# Helper LLM Call
def get_llm():
    api_key = os.getenv("OPENAI_API_KEY")
    print(f"Using OpenAI API Key: {api_key[:4]}...{api_key[-4:]}")  # Debugging line to confirm API key is loaded
    if not api_key:
        raise HTTPException(status_code=500, detail="Missing API Key configuration.")
    return ChatOpenAI(model="gpt-4o", temperature=0.2, openai_api_key=api_key)

@app.post("/api/v1/analyze", response_model=TestCaseResponse)
async def analyze_requirement(payload: RequirementPayload, llm=Depends(get_llm)):
        # 1. We bind the Pydantic schema directly to the model to guarantee pure JSON
    structured_llm = llm.with_structured_output(TestCaseResponse)

    template = """
    You are an expert QA Architect. Analyze the following product requirement and generate testing intelligence structure.
    
    Requirement: {requirement}
    Context: {context}
    """
    # """
    # Analyze the following product requirement and generate testing intelligence structure.
    # Requirement: {requirement}
    # Context: {context}

    # Respond strictly in valid JSON format with keys:
    # "exploratory_charters": [], "edge_cases": [], "negative_cases": [], "matrix_recommendations": [], "risk_factors": [], "predicted_defect_areas": []
    # """
    prompt = PromptTemplate.from_template(template)
    chain = prompt | structured_llm
    
    try:
        response = await chain.ainvoke({"requirement": payload.text, "context": payload.context})
        # import json
        # return json.loads(response.content)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Structural Processing failure: {str(e)}")

@app.post("/api/v1/chat")
async def chat_assistant(payload: ChatPayload, llm=Depends(get_llm)):
    messages = [{"role": "system", "content": "You are an expert QA Architect assistant. Help manual testers design strategies, uncover edge cases, and debug issues."}]
    for msg in payload.history:
        messages.append(msg)
    messages.append({"role": "user", "content": payload.message})
    
    try:
        response = await llm.ainvoke(messages)
        return {"response": response.content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
    # uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
