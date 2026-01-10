from typing import List, Union
import numpy as np
from sentence_transformers import SentenceTransformer
from functools import lru_cache

# We encountered this issue when rerunning the code, it made the computers very slow, so we added lru_cache to cache the model after first load.
@lru_cache(maxsize=1)
def get_model(model_name: str = "all-MiniLM-L6-v2") -> SentenceTransformer:
    """Loads and caches the model."""
    print(f"Loading embedding model: {model_name}...")
    return SentenceTransformer(model_name)

def encode_texts(texts: Union[str, List[str]], model_name: str = "all-MiniLM-L6-v2") -> np.ndarray:
    """
    Turns text into vector embeddings.
    """
    model = get_model(model_name)
    
    if isinstance(texts, str):
        texts = [texts]
        
    embeddings = model.encode(texts, show_progress_bar=False)
    
    return np.array(embeddings, dtype="float32")