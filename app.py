from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from agents.university_agent import UniversityAssistantAgent
from services.rag_service import RAGService
from services.source_service import SourceService

app = FastAPI(title="University Knowledge Assistant")

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/Assets", StaticFiles(directory="Assets"), name="Assets")

# HTML templates
templates = Jinja2Templates(directory="templates")

# Initialize services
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

        # Ask the AI Agent
        result = assistant.run_agent(question.question)

        answer = result["answer"]
        source_type = result["source_type"]

        sources = []

        # Only retrieve university PDF citations if RAG was used
        if source_type == "rag":

            documents = rag_service.retrieve_documents(question.question)

            sources = SourceService.extract_sources(documents)

        return JSONResponse(
            content={
                "answer": answer,
                "sources": sources,
                "source_type": source_type
            }
        )

    except Exception as e:

        return JSONResponse(
            content={
                "answer": str(e),
                "sources": [],
                "source_type": "error"
            },
            status_code=500
        )