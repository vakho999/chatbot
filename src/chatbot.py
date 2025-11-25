from typing import List, Optional
import logging


from langchain.chains import ConversationalRetrievalChain
from langchain.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.llms import OpenAI


from langchain.prompts import PromptTemplate


from langchain.docstore.document import Document
from .vector_store import VectorStoreManager


logger = logging.getLogger("rag.chatbot")




class RAGChatbot:
def __init__(self, vs: VectorStoreManager, llm_model: str = "gpt-4o-mini", temperature: float = 0.0):
self.vs = vs
self.memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
try:
self.llm = ChatOpenAI(temperature=temperature)
except Exception:
self.llm = OpenAI(temperature=temperature)


if vs.store is None:
raise RuntimeError("Vector store not initialized in VectorStoreManager")


retriever = vs.store.as_retriever(search_kwargs={"k": 4})


self.chain = ConversationalRetrievalChain.from_llm(
llm=self.llm, retriever=retriever, memory=self.memory, return_source_documents=True
return {"answer": response.get("answer"), "sources": sources}