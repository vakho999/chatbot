from typing import List, Optional
import os
import logging


from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from langchain.docstore.document import Document


logger = logging.getLogger("rag.vector_store")




class VectorStoreManager:
def __init__(self, persist_directory: str = "./vector_store", model_name: str = "sentence-transformers/all-MiniLM-L6-v2"): # type: ignore
self.persist_directory = persist_directory
self.model_name = model_name
self.embeddings = HuggingFaceEmbeddings(model_name=self.model_name)
os.makedirs(self.persist_directory, exist_ok=True)
self.store: Optional[FAISS] = None


def create_store(self, docs: List[Document]):
logger.info("Creating FAISS vector store from docs...")
self.store = FAISS.from_documents(docs, self.embeddings)
logger.info("Vector store created (in-memory).")


def save(self, file_path: str = "./vector_store/faiss_index"):
if self.store is None:
raise RuntimeError("Store is empty, create it first")
self.store.save_local(file_path)
logger.info("Vector store saved to %s", file_path)


def load(self, file_path: str = "./vector_store/faiss_index"):
logger.info("Loading FAISS store from %s...", file_path)
self.store = FAISS.load_local(file_path, self.embeddings)
logger.info("Vector store loaded.")


return self.store.similarity_search_with_score(query, k=k)