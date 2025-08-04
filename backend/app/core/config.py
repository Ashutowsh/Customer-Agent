import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = os.getenv("PROJECT_NAME")
    REDIS_URL = os.getenv("REDIS_URL")
    VECTOR_DB_HOST = os.getenv("VECTOR_DB_HOST")
    DATABASE_URL = os.getenv("DATABASE_URL")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    DEBUG = os.getenv("DEBUG") == "True"
    VECTOR_DB_RAG_COLLECTION = os.getenv("VECTOR_DB_RAG_COLLECTION")
    SECRET_KEY = os.getenv("SECRET_KEY")
    ALGORITHM = os.getenv("ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")

settings = Settings()
