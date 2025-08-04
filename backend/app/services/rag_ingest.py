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

embedding_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

def upsert_complaint_vector(complaint_id: str):
    db = SessionLocal()
    complaint = db.query(Complaint).get(complaint_id)
    user = complaint.user

    if not complaint.summary:
        return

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

    QdrantVectorStore.from_documents(
        documents=[doc],
        url=settings.VECTOR_DB_HOST,
        collection_name=settings.VECTOR_DB_RAG_COLLECTION,
        embedding=embedding_model
    )

    print("Indexing of New Complaint Document Done...")
    db.close()