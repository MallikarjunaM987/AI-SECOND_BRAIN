# AI Second Brain (Local RAG) 🧠

A privacy-first, fully local AI assistant that learns from your PDFs. Built with Ollama (Llama 3), LangChain, FAISS, and Streamlit.

## ✨ Features
- **100% Local**: No data ever leaves your machine. Privacy-first by design.
- **RAG Architecture**: Uses Retrieval-Augmented Generation to answer questions based on your specific documents.
- **Multi-PDF Support**: Drop multiple PDFs in the `data/` folder and the AI will learn from all of them.
- **Source Attribution**: The AI identifies exactly which PDF it used to generate its answer.
- **Premium UI**: Modern dark-themed chat interface.

## 🚀 Getting Started

### 1. Prerequisites
- [Ollama](https://ollama.com/) installed.
- Llama 3 model downloaded: `ollama run llama3`.

### 2. Installation
Clone the repository and install the dependencies:
```bash
pip install langchain langchain-community ollama pypdf streamlit faiss-cpu
```

### 3. Usage
1. Place your PDF files in the `data/` directory.
2. Ingest the documents:
    ```bash
    python ingest.py
    ```
3. Launch the AI Brain:
    ```bash
    python -m streamlit run main.py
    ```

## 🛠️ Tech Stack
- **LLM**: Llama 3 (via Ollama)
- **Framework**: LangChain
- **Vector Store**: FAISS
- **UI**: Streamlit
- **Embeddings**: Ollama Embeddings
