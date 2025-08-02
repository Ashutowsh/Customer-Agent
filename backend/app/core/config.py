import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = os.getenv("PROJECT_NAME")
    REDIS_URL = os.getenv("REDIS_URL")
    VECTOR_DB_HOST = os.getenv("VECTOR_DB_HOST")
    DEBUG = os.getenv("DEBUG") == "True"

settings = Settings()
