from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

# Connection string for local PG16 instance
CONNECTION_STRING = "postgresql+psycopg://langchain:langchain@localhost:6024/langchain"
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Initialize vector store table
vector_store = PGVector(
    embeddings=embeddings,
    collection_name="knowledge_base",
    connection=CONNECTION_STRING,
    use_jsonb=True,
)

# Add sample documents
docs = [
    Document(page_content="LangGraph builds stateful multi-agent workflows.", metadata={"source": "doc1"}),
    Document(page_content="pgvector turns PostgreSQL into a fast vector store.", metadata={"source": "doc2"}),
]
vector_store.add_documents(docs)