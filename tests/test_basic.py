from src.document_processor import DocumentProcessor




def test_chunking():
dp = DocumentProcessor(chunk_size=200, chunk_overlap=20)
doc = dp.load_document("./data/sample_documents/doc2.txt")
chunks = dp.docs_to_chunks([doc])
assert len(chunks) > 0