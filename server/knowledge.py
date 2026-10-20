import os

from pathlib import Path
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_postgres import PGVector
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# Connection string for local PG16 instance
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Initialize vector store table
vector_store = PGVector(
    embeddings=embeddings,
    collection_name="knowledge_base",
    connection=os.getenv("PGVECTOR_CONNECTION_STRING"),
    use_jsonb=True,
)

# function for calling the semantics in the corpus (knowledge body)
def retrieve(query: str, source: str, k: int = 3):
    return vector_store.similarity_search(query, k=k, filter={"source": source})

# docs = [
#     Document(page_content="LangGraph builds stateful multi-agent workflows.", metadata={"source": "doc1"}),
#     Document(page_content="pgvector turns PostgreSQL into a fast vector store.", metadata={"source": "doc2"}),
# ]

# Add sample documents
def ingest(docs):
    vector_store.add_documents(docs)


def load_body(path="corpus"):
    docs = [
        Document(page_content=f.read_text(), metadata={"source": f.stem}) for f in Path(path).glob("*.md")
    ]
    split = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=50)

    return split.split_documents(docs)

# export
if __name__ == "__main__":
    chunk = load_body()
    print(f"loaded {len(chunk)} chunks")

    ingest(chunk)
    print("ingested")