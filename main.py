import os
import argparse
from src.utils import setup_logger, ensure_dir, list_docs
from src.document_processor import DocumentProcessor
from src.vector_store import VectorStoreManager
from src.chatbot import RAGChatbot


logger = setup_logger()




def build_index(data_folder: str, persist: bool = False):
dp = DocumentProcessor()
files = list_docs(data_folder)
logger.info("Found files: %s", files)
chunks = dp.load_and_split(files)
vsm = VectorStoreManager()
vsm.create_store(chunks)
if persist:
vsm.save()
return vsm




def interactive_chat(vsm: VectorStoreManager):
bot = RAGChatbot(vs=vsm)
print("RAG Chatbot ready. Type 'exit' to quit.")
while True:
q = input("You: ")
if not q or q.strip().lower() in ("exit", "quit"):
break
out = bot.ask(q)
print("\nAnswer:\n", out["answer"])
print("\nSources:")
for s in out["sources"]:
print(" -", s)
print("\n---\n")
interactive_chat(vsm)