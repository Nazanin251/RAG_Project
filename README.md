
# 📚 RAG Document QA System

**Chat with your PDF documents using LangChain, Qdrant, and OpenAI (GPT-4o).**

This project implements a **Retrieval-Augmented Generation (RAG)** system that allows users to upload or reference a PDF document and ask questions about its content. The system retrieves relevant passages from the document and generates precise answers with source citations.

---

## 🚀 Features

*   **PDF Ingestion:** Automatic text chunking and embedding of PDF files.
*   **Vector Search:** Uses **Qdrant** (running via Docker) for fast and scalable semantic search.
*   **Intelligent Answers:** Powered by **GPT-4o-mini** to provide concise and accurate responses.
*   **Source Citations:** Displays the exact text chunks used to generate the answer for transparency.
*   **Interactive UI:** Built with **Streamlit** for a clean, chat-like experience.

---

## 🏗️ Architecture

```text
[PDF Document] 
      ⬇
[Text Chunker] (RecursiveCharacterTextSplitter)
      ⬇
[OpenAI Embeddings] (text-embedding-3-small)
      ⬇
[Qdrant Vector DB] ⬅ [Streamlit UI] ⬅ [User Question]
      ⬇                      ⬇
[LangChain Retriever] ➡ [GPT-4o-mini] ➡ [Answer + Sources]
```

---

## 🛠️ Tech Stack

*   **Language:** Python 3.10+
*   **Orchestration:** LangChain
*   **Vector Database:** Qdrant (Docker)
*   **LLM & Embeddings:** OpenAI GPT-4o-mini & text-embedding-3-small
*   **Frontend:** Streamlit
*   **PDF Processing:** PyPDF

---

## ⚙️ Setup & Installation

### 1. Prerequisites
*   Python 3.10 or higher
*   Docker (for Qdrant)
*   An API Key (OpenAI or compatible provider like MetisAI)

### 2. Clone the Repository
```bash
git clone https://github.com/your-username/rag-book-qa.git
cd rag-book-qa
```

### 3. Install Dependencies
```bash
pip install langchain langchain-openai langchain-community qdrant-client pypdf streamlit python-dotenv langchain-qdrant
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://api.metisai.ir/openai/v1  # Optional: If using a proxy/custom provider
QDRANT_URL=http://localhost:6333
COLLECTION_NAME=my_docs
```

### 5. Run Qdrant Vector DB
Start Qdrant using Docker:
```bash
docker run -d -p 6333:6333 -p 6334:6334 qdrant/qdrant
```

---

## 📖 Usage

### Step 1: Ingest Data
Before asking questions, you need to process your PDF and store it in the vector database.
1. Place your PDF file in the `src/` directory (e.g., `src/Ryanair-2024-Annual-Report.pdf`).
2. Update the filename in `src/ingest.py` if necessary.
3. Run the ingestion script:

```bash
python src/ingest.py
```
*You will see "Ingestion Complete!" once finished.*

### Step 2: Launch the App
Start the Streamlit interface:

```bash
streamlit run src/ui_streamlit.py
```

Open your browser at `http://localhost:8501` to start chatting with your document!

---

## 📂 Project Structure

```text
rag-book-qa/
├─ src/
│  ├─ ingest.py        # Pipeline to load PDF, chunk text, and save to Qdrant
│  ├─ rag_chain.py     # Logic for retrieval and LLM generation
│  └─ ui_streamlit.py  # Streamlit frontend application
├─ .env                # API keys and configuration
└─ README.md           # Project documentation
```

---
## 📬 Contact

Created by **Nazanin Fatemi**.  
If you found this helpful, please give it a ⭐️!

## 📄 License
[MIT](https://choosealicense.com/licenses/mit/)
```

