from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

docs = [
    Document(
        page_content="""
        Employees are entitled to 20 paid leaves per year.
        Notice period is 60 days.
        Working hours are 9 AM to 6 PM.
        """
    )
]

vector_db = FAISS.from_documents(
    docs,
    embeddings
)

vector_db.save_local("hr_vector_db")

print("Database Created")