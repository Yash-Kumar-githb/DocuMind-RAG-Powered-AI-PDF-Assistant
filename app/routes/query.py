from fastapi import APIRouter, UploadFile, File
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI
from app.vector import vector_db

from dotenv import load_dotenv
import os

load_dotenv()


router = APIRouter(
    prefix="/workspace",
    tags=["workspace"],
)




@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Save uploaded PDF
    pdf_path = Path("app/data") / file.filename

    with open(pdf_path, "wb") as f:
        f.write(await file.read())


    # Load PDF
    loader = PyPDFLoader(str(pdf_path))
    docs = loader.load()



    # Split docs  into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=400
    )
    chunks = splitter.split_documents(docs)



    # Add chunks to Qdrant
    vector_db.add_documents(chunks)



    return {
        "filename": file.filename,
        "message": "PDF uploaded and indexed successfully",
        "chunks": len(chunks)
    }







# Gemini LLM


llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)



@router.post("/query")
async def query(question: str):

     # 1. Search relevant chunks from Qdrant
    search_result =vector_db.similarity_search(query=question)
    


     # 2. Create context
    context = " ".join(
    [
        f"[Page {result.metadata.get('page', 'unknown')}] {result.page_content}"
        for result in search_result
    ])


     # 3. Create prompt
    PROMPT = f"""You are a helpful assistant that answers questions based on the provided context,
                         if the context does not contain the answer,respond with "I don't know".
                          Context:
                          {context}

                          Question:
                          {question}
      
                  """
    # 4. Call Gemini
    response = llm.invoke(PROMPT)

   

    # 5. Return final answer
    return {
    "question": question,
    "answer": response.text,
    "source": search_result[0].metadata.get("source", "unknown"),
    "page": search_result[0].metadata.get("page", "unknown")
    }


