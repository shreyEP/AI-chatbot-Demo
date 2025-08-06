# core/ai_models.py

from sentence_transformers import SentenceTransformer 
from functools import lru_cache


@lru_cache(maxsize=1)
def get_embedding_model(): 
    try: 
        return SentenceTransformer("all-MiniLM-L6-v2")
    except Exception as e:
        raise ValueError(f"Failed to load embedding model: {e}")


 