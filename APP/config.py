import os
from dotenv import load_dotenv

load_dotenv()
class Settings:
    GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
    QDRANT_API_KEY=os.getenv("QUARDANT_API_KEY")
    QDRANT_CLUSTER_KEY=os.getenv("QUARDANT_CLUSTER_KEY")
    QDRANT_COLLECION="enterprice rag"
    
    GROQ_API_KEY=os.getenv("GROQ_API_KE")
    GROQ_MODEL="llama-3.3-70b-versatile"
    
settings=Settings()

