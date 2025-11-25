# Multi-Document RAG Chatbot (LangChain)


## Quickstart


1. Create virtual env: `python -m venv .venv` and activate it.
2. Install: `pip install -r requirements.txt`
3. Add documents to `data/sample_documents/` (pdf or txt).
4. Build index and run: `python main.py --data ./data/sample_documents`


## Features
- multiple PDF/TXT upload (place in data/sample_documents)
- intelligent splitting using LangChain's RecursiveCharacterTextSplitter
- FAISS vector store + HuggingFace sentence-transformers embeddings
- ConversationalRetrievalChain with memory and source listing