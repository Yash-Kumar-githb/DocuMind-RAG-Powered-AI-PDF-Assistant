from fastapi import FastAPI
from app.routes.query import router as query_router




app = FastAPI(
    title = "DocuMind",
    description = "This is a RAG API that uses geminini's model ",
    version = "1.0.0",
   
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DocuMind — RAG-Powered AI PDF Assistant API",
        "routes": {
            "upload_pdf": "/workspace/upload",
            "ask_question": "/workspace/query",
            "docs": "/docs"
        }
    }



app.include_router(query_router)


