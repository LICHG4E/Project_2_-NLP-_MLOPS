import os
import numpy as np
import pytest
from src.embeddings import encode_texts
from src.embedding import VectorStore

def test_embedding_shape_and_type():
    """Test if the embedding model returns valid numpy arrays."""
    text = "Bosch Drill 5000"
    vector = encode_texts(text)
    
    assert isinstance(vector, np.ndarray)
    # Here we check shape (MiniLM should be 384 dimensions)
    assert vector.shape[1] == 384
    # Here we check it's not empty
    assert vector.size > 0
    # Here we check data type is float32 (required for FAISS) We ecnontered type issues before.
    assert vector.dtype == "float32"

def test_vector_store_build_and_search():
    """Test the full flow: Build index -> Search -> specific result."""
    # We used dummy data for testing for speed.
    texts = ["Red screwdriver", "Blue hammer", "Green drill"]
    metadata = [
        {"item_id": "1", "name": "Screwdriver"}, 
        {"item_id": "2", "name": "Hammer"}, 
        {"item_id": "3", "name": "Drill"}
    ]

    store = VectorStore()
    store.build_from_texts(texts, metadata)

    # "Red tool" should be closest to "Red screwdriver", ofc this is done after examining the data ourselves.
    results = store.search("Red tool", k=1)
    
    assert len(results) == 1
    assert results[0]["name"] == "Screwdriver"
    assert "search_score" in results[0]
    assert results[0]["search_score"] > 0

def test_vector_store_save_and_load(tmp_path):
    """Test if we can save the index to disk and load it back."""
    # Define temp paths
    index_path = tmp_path / "test_index.bin"
    meta_path = tmp_path / "test_meta.json"
    
    store = VectorStore(index_path=str(index_path), metadata_path=str(meta_path))
    texts = ["Test Item A", "Test Item B"]
    meta = [{"id": "A"}, {"id": "B"}]
    
    store.build_from_texts(texts, meta)
    store.save()

    assert index_path.exists()
    assert meta_path.exists()

    new_store = VectorStore(index_path=str(index_path), metadata_path=str(meta_path))
    new_store.load()

    assert new_store.index.ntotal == 2
    assert len(new_store.metadata) == 2
    assert new_store.metadata[0]["id"] == "A"