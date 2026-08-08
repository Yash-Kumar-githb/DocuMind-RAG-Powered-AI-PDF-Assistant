# DocuMind — RAG-Powered AI PDF Assistant

DocuMind is a **Retrieval-Augmented Generation (RAG)** based AI PDF assistant that allows users to upload PDF documents and ask questions about their content.

The application extracts text from PDF documents, splits it into smaller chunks, generates embeddings using Google Gemini, stores them in Qdrant, retrieves relevant information using semantic search, and generates context-aware answers using Gemini.

## 📸 Screenshots

### Swagger API Documentation

![Swagger UI](screenshots/swagger.png)

### PDF Upload

![PDF Upload](screenshots/upload.png)

### RAG Question Answering

![Question Answering](screenshots/query.png)

## 🚀 Features

- 📄 Upload PDF documents
- 🔍 Extract text from PDFs
- ✂️ Split documents into smaller chunks
- 🧠 Generate embeddings using Google Gemini
- 🗄️ Store document embeddings in Qdrant
- 🔎 Perform semantic similarity search
- 🤖 Generate context-aware answers using Google Gemini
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

- **Python**
- **FastAPI**
- **LangChain**
- **Google Gemini**
- **Qdrant**
- **Docker**
- **PyPDFLoader**
- **REST API**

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
├── screenshots/
│   ├── swagger.png
│   ├── upload.png
│   └── query.png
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

> **Important:** Never commit your `.env` file or API keys to GitHub.

## 🐳 Start Qdrant

Make sure **Docker Desktop** is running.

Start Qdrant:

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

Swagger UI provides an interactive interface for testing the API endpoints.

## 📤 Upload PDF

### Endpoint

```text
POST /workspace/upload
```

Upload a PDF document to the API.

The application will:

1. Save the uploaded PDF
2. Extract text using PyPDFLoader
3. Split the text into smaller chunks
4. Generate embeddings using Google Gemini
5. Store the embeddings in Qdrant

## ❓ Ask Questions

### Endpoint

```text
POST /workspace/query
```

Ask a question about the uploaded PDF.

Example:

```text
What is the main objective of this document?
```

The system performs a similarity search in Qdrant, retrieves relevant document chunks, and sends the retrieved context to Gemini to generate the final answer.

## 🔄 RAG Pipeline

```text
PDF Upload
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
Relevant Document Context
    ↓
Gemini LLM
    ↓
Final Answer
```

## 🔐 Environment Variables

| Variable | Description |
|----------|-------------|
| `GOOGLE_API_KEY` | Google Gemini API key |

## 🚧 Future Improvements

- 🌐 Add a web-based frontend
- 📚 Support multiple PDF documents
- 📑 Improve source and page citations
- 🔐 Add authentication
- 🗂️ Add document metadata filtering
- ☁️ Deploy the API to the cloud
- 🗄️ Use Qdrant Cloud for production
- 💬 Add conversation history

## 👨‍💻 Author

**Yash Kumar**

GitHub:  
https://github.com/Yash-Kumar-githb
