from services.rag_service import RAGService
from services.source_service import SourceService
from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from agents.university_agent import UniversityAssistantAgent

app = FastAPI(title="University Knowledge Assistant")
app.mount("/static", StaticFiles(directory="static"), name="static")

app.mount("/Assets", StaticFiles(directory="Assets"), name="Assets")

# Serve CSS & JavaScript
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML Templates
templates = Jinja2Templates(directory="templates")

# Load AI Agent only once
assistant = UniversityAssistantAgent()
rag_service = RAGService()

class Question(BaseModel):
    question: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/ask")
async def ask_question(question: Question):

    try:

        # Retrieve relevant documents
        documents = rag_service.retrieve_documents(question.question)

        # Extract source information
        sources = SourceService.extract_sources(documents)

        # Generate AI answer
        answer = assistant.run_agent(question.question)

        return JSONResponse(
            content={
                "answer": answer,
                "sources": sources
            }
        )

    except Exception as e:

        return JSONResponse(
            content={
                "answer": str(e),
                "sources": []
            },
            status_code=500
        )