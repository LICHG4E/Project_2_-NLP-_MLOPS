import os
import pandas as pd
import pytest
from src.bm25_search import make_bm25_model, bm25_search

def test_bm25_search_real_data():
    csv_path = os.path.join('data', 'preprocessed_spare_parts.csv')
    df = pd.read_csv(csv_path)
    descriptions = df['item_description'].astype(str).tolist()
    model, texts = make_bm25_model(descriptions)
    query = 'motors micromotors carbon brushes'
    results = bm25_search(model, texts, query, top_k=3)
    assert isinstance(results, list)
    assert len(results) > 0
    found = any(any(word in r[0].lower() for word in query.split()) for r in results)
    assert found
