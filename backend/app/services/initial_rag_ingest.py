from dotenv import load_dotenv
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from app.models.user import User
from app.models.complaint import Complaint
from app.core.db import SessionLocal 
from app.core.config import settings

from langchain_core.documents import Document

load_dotenv()

def load_complaint_documents():
    db = SessionLocal()
    documents = []
    
    users = db.query(User).all()
    
    for user in users:
        complaints = db.query(Complaint).filter_by(user_id=str(user.id)).all()
        for complaint in complaints:
            if not complaint.summary:
                continue

            text = f"Complaint Summary: {complaint.summary}\nUrgency: {complaint.urgency}\nType: {complaint.type}"
            doc = Document(
                page_content=text,
                metadata={
                    "user_id": str(user.id),
                    "complaint_id": str(complaint.id),
                    "created_at": str(complaint.submitted_at),
                },
                id=f"complaint-{complaint.id}"
            )
            documents.append(doc)

    db.close()
    return documents

docs = load_complaint_documents()

embedding_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vector_store = QdrantVectorStore.from_documents(
    documents=docs,
    url=settings.VECTOR_DB_HOST,
    collection_name=settings.VECTOR_DB_RAG_COLLECTION,
    embedding=embedding_model
)

print("Indexing of Documents Done...")