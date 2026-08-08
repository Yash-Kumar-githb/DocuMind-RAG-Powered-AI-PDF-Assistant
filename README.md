# DocuMind — RAG-Powered AI PDF Assistant

DocuMind is a Retrieval-Augmented Generation (RAG) based AI PDF assistant that allows users to upload PDF documents and ask questions about their content.

The application processes PDF documents, creates embeddings using Google Gemini, stores them in Qdrant, retrieves relevant information using semantic search, and generates context-aware answers using Gemini.

## 🚀 Features

- 📄 Upload PDF documents
- 🔍 Extract text from PDFs
- ✂️ Split documents into smaller chunks
- 🧠 Generate embeddings using Google Gemini
- 🗄️ Store embeddings in Qdrant
- 🔎 Perform semantic similarity search
- 🤖 Generate answers using Google Gemini
- ⚡ FastAPI REST API
- 📚 Interactive Swagger API documentation
- 🐳 Docker-based Qdrant setup

## 🏗️ Architecture

```text
                    PDF Upload
                        │
                        ▼
                  PyPDFLoader
                        │
                        ▼
                 Text Chunking
                        │
                        ▼
              Gemini Embeddings
                        │
                        ▼
                    Qdrant
                        │
                        │
User Question ──────────┘
        │
        ▼
   Similarity Search
        │
        ▼
 Relevant PDF Chunks
        │
        ▼
      Gemini LLM
        │
        ▼
    Final Answer
```

## 🛠️ Tech Stack

- Python
- FastAPI
- LangChain
- Google Gemini
- Qdrant
- Docker
- PyPDFLoader
- REST API

## 📁 Project Structure

```text
DocuMind-RAG-Powered-AI-PDF-Assistant/
│
├── app/
│   ├── routes/
│   │   └── query.py
│   ├── data/
│   ├── main.py
│   └── vector.py
│
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Yash-Kumar-githb/DocuMind-RAG-Powered-AI-PDF-Assistant.git

cd DocuMind-RAG-Powered-AI-PDF-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv nvenv
```

Activate the environment on Windows:

```bash
nvenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

> Never commit your `.env` file or API keys to GitHub.

## 🐳 Start Qdrant

Make sure Docker Desktop is running.

Start Qdrant using:

```bash
docker compose up -d
```

Qdrant will be available at:

```text
http://localhost:6333
```

## ▶️ Run the API

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## 📚 API Documentation

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Swagger UI allows you to interactively test the API.

## 📤 Upload PDF

Endpoint:

```text
POST /workspace/upload
```

Upload a PDF document.

The application will:

1. Save the PDF
2. Extract its text
3. Split the text into chunks
4. Generate embeddings
5. Store the embeddings in Qdrant

## ❓ Ask Questions

Endpoint:

```text
POST /workspace/query
```

Ask questions about the uploaded PDF.

Example:

```text
What is the main objective of this document?
```

The system retrieves relevant document chunks and sends the context to Gemini to generate the answer.

## 🔄 RAG Pipeline

```text
PDF
 ↓
Text Extraction
 ↓
Text Chunking
 ↓
Gemini Embeddings
 ↓
Qdrant Vector Database
 ↓
Semantic Similarity Search
 ↓
Relevant Context
 ↓
Gemini LLM
 ↓
Answer
```

## 🔐 Environment Variables

| Variable | Description |
|----------|-------------|
| `GOOGLE_API_KEY` | Google Gemini API key |

## 🚧 Future Improvements

- Add a web-based frontend
- Support multiple PDF documents
- Improve source and page citations
- Add authentication
- Add document metadata filtering
- Deploy FastAPI to the cloud
- Use Qdrant Cloud for production
- Add conversation history

## 👨‍💻 Author

**Yash Kumar**

GitHub:  
https://github.com/Yash-Kumar-githb




