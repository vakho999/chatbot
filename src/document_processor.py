from typing import List, Tuple
import os
from pathlib import Path
import logging


from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter


import PyPDF2


logger = logging.getLogger("rag.document_processor")




class DocumentProcessor:
def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
self.splitter = RecursiveCharacterTextSplitter(
chunk_size=chunk_size, chunk_overlap=chunk_overlap
)


def load_pdf(self, path: str) -> str:
logger.info(f"Loading PDF: {path}")
text = []
try:
with open(path, "rb") as f:
reader = PyPDF2.PdfReader(f)
for page in reader.pages:
page_text = page.extract_text() or ""
text.append(page_text)
except Exception as e:
logger.exception("Failed to read PDF")
raise
return "\n".join(text)


def load_txt(self, path: str) -> str:
logger.info(f"Loading TXT: {path}")
with open(path, "r", encoding="utf-8") as f:
return f.read()


def load_document(self, path: str) -> Document:
p = Path(path)
if not p.exists():
raise FileNotFoundError(path)
suf = p.suffix.lower()
if suf == ".pdf":
text = self.load_pdf(path)
elif suf == ".txt":
text = self.load_txt(path)
else:
text = self.load_txt(path)
metadata = {"source": str(path)}
return Document(page_content=text, metadata=metadata)


def docs_to_chunks(self, docs: List[Document]) -> List[Document]:
chunks = []
for doc in docs:
pieces = self.splitter.split_text(doc.page_content)
for i, p in enumerate(pieces):
chunks.append(
Document(page_content=p, metadata={**doc.metadata, "chunk": i})
)
return chunks
return self.docs_to_chunks(loaded)