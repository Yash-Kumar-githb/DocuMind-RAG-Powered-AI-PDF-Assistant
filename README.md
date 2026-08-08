# DocuMind — RAG-Powered AI PDF Assistant

DocuMind is a Retrieval-Augmented Generation (RAG) based AI PDF assistant that allows users to upload PDF documents and ask questions about their content.

The application extracts text from PDF documents, splits it into smaller chunks, generates embeddings using Google Gemini, stores them in **Qdrant Cloud**, retrieves relevant information using semantic search, and generates context-aware answers using Gemini.

## 📸 Screenshots

### Swagger API Documentation

![Swagger UI](screenshots/swagger.png)

### PDF Upload

![PDF Upload](screenshots/upload.png)

### RAG Question Answering

![Question Answering](screenshots/query.png)

---

## 🚀 Features

* 📄 Upload PDF documents
* 🔍 Extract text from PDFs
* ✂️ Split documents into smaller chunks
* 🧠 Generate embeddings using Google Gemini
* 🗄️ Store document embeddings in Qdrant Cloud
* 🔎 Perform semantic similarity search
* 🤖 Generate context-aware answers using Google Gemini
* ⚡ FastAPI REST API
* 📚 Interactive Swagger API documentation
* ☁️ Cloud-based vector database using Qdrant Cloud

---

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
                  Qdrant Cloud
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

---

## 🛠️ Tech Stack

* Python
* FastAPI
* LangChain
* Google Gemini
* Qdrant Cloud
* PyPDFLoader
* REST API
* Uvicorn

---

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
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/Yash-Kumar-githb/DocuMind-RAG-Powered-AI-PDF-Assistant.git

cd DocuMind-RAG-Powered-AI-PDF-Assistant
```

## 2. Create a virtual environment

```bash
python -m venv nvenv
```

### Activate the environment on Windows

```bash
nvenv\Scripts\activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Configure Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key

QDRANT_URL=your_qdrant_cloud_url
QDRANT_API_KEY=your_qdrant_cloud_api_key
```

### Environment Variables

| Variable         | Description              |
| ---------------- | ------------------------ |
| `GOOGLE_API_KEY` | Google Gemini API key    |
| `QDRANT_URL`     | Qdrant Cloud cluster URL |
| `QDRANT_API_KEY` | Qdrant Cloud API key     |

> **Important:** Never commit your `.env` file or API keys to GitHub.

Make sure `.env` is included in `.gitignore`.

---

# ☁️ Qdrant Cloud

DocuMind uses **Qdrant Cloud** as its vector database.

The application connects directly to the Qdrant Cloud cluster using the following environment variables:

```env
QDRANT_URL=your_qdrant_cloud_url
QDRANT_API_KEY=your_qdrant_cloud_api_key
```

Qdrant Cloud stores the document embeddings and enables semantic similarity search during question answering.

No local Qdrant server or Docker setup is required.

---

# ▶️ Run the API

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

# 📚 API Documentation

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Swagger UI provides an interactive interface for testing the API endpoints.

---

# 📤 Upload PDF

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
5. Store the embeddings in Qdrant Cloud

---

# ❓ Ask Questions

### Endpoint

```text
POST /workspace/query
```

Ask a question about the uploaded PDF.

### Example

```text
What is the main objective of this document?
```

The system performs a similarity search in Qdrant Cloud, retrieves the most relevant document chunks, and sends the retrieved context to Gemini to generate the final answer.

---

# 🔄 RAG Pipeline

```text
PDF Upload
    ↓
Text Extraction
    ↓
Text Chunking
    ↓
Gemini Embeddings
    ↓
Qdrant Cloud
    ↓
Semantic Similarity Search
    ↓
Relevant Document Context
    ↓
Gemini LLM
    ↓
Final Answer
```

---

# 🧠 How DocuMind Works

### 1. Document Ingestion

The user uploads a PDF through the FastAPI endpoint.

### 2. Text Extraction

PyPDFLoader extracts the text from the uploaded PDF.

### 3. Text Chunking

The extracted text is divided into smaller chunks to make retrieval more effective.

### 4. Embedding Generation

Google Gemini generates vector embeddings for each document chunk.

### 5. Vector Storage

The embeddings are stored in Qdrant Cloud.

### 6. Semantic Retrieval

When the user asks a question, the question is converted into an embedding and Qdrant Cloud performs a similarity search.

### 7. Context-Aware Generation

The most relevant PDF chunks are provided as context to Gemini, which generates the final answer.

---

# 🔐 Environment Variables

```env
GOOGLE_API_KEY=your_google_api_key
QDRANT_URL=your_qdrant_cloud_url
QDRANT_API_KEY=your_qdrant_cloud_api_key
```

Never expose these credentials publicly or commit them to GitHub.

---

# 🚧 Future Improvements

* 🌐 Add a web-based frontend
* 📚 Support multiple PDF documents
* 📑 Improve source and page citations
* 🔐 Add authentication
* 🗂️ Add document metadata filtering
* 💬 Add conversation history
* 🧠 Improve retrieval and reranking
* 📊 Add document management
* 🚀 Improve production scalability

---

# 👨‍💻 Author

**Yash Kumar**

GitHub:
https://github.com/Yash-Kumar-githb
