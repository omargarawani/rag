# RAG: Ask Anything About Your PDF

This repository implements a simple **Retrieval-Augmented Generation (RAG)** system that lets users upload a PDF and ask natural-language questions about it via a Streamlit interface.

Upload a PDF → the app extracts text → builds a semantic index → and then answers your questions based on the relevant content under the hood.

**No documentation file yet — this README will guide you through how to use it!**

---

## 🧠 What This Does

This project lets you:

1. Upload a PDF file using a web UI
2. Extract text from that PDF
3. Build a vector index of the document’s content
4. Use semantic search + summarization to answer questions about the PDF

All processing is done using a FastAPI backend and a Streamlit frontend.

---

## 🚀 Features

- 🔎 **PDF Semantic Search + Q&A**
- 📄 PDF text extraction
- 📚 Embeddings + vector index (FAISS)
- 🧠 Chunk-based retrieval + summarization
- 💬 Answer generation grounded in the PDF content

---

## 🔧 How It Works

1. **Upload a PDF**
   - The frontend sends the PDF to the FastAPI backend.
2. **Text Extraction**
   - The server extracts raw text from the PDF.
3. **Chunking**
   - Text is split into pieces and embedded.
4. **Indexing**
   - A FAISS semantic index is built from the embeddings.
5. **RAG Query**
   - When you ask a question, the top similar chunks are retrieved.
   - Summarization models generate a concise answer from top chunks.

---

## 🧪 Example Flow

1. Run the backend server
2. Open the Streamlit app
3. Upload any PDF file
4. Ask a question like:
   > “What are the main takeaways from this section?”

The app will return a summarized answer based on the PDF’s contents.

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| Backend  | FastAPI + Uvicorn |
| Frontend | Streamlit |
| Embeddings | Sentence Transformers |
| Index     | FAISS |
| PDF Text Extraction | PyPDF2 |
| Model     | Transformers (LLMs for summarization & answering) |

---

## 📁 Project Files

├── app.py # Streamlit frontend
├── rag-pdf.ipynb # Notebook with RAG PDF processing steps
├── requirements.txt # Required Python packages
