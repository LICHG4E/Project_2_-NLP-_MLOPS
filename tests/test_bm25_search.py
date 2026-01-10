import pandas as pd
from src.bm25_search import BM25Search
from src.config import PREPROCESSED_CSV_PATH

def test_bm25_search_real_data():
    df = pd.read_csv(PREPROCESSED_CSV_PATH)
    descriptions = df['item_description'].astype(str).tolist()
    bm25 = BM25Search(descriptions)
    query = 'motors micromotors carbon brushes'
    results = bm25.search(query, top_k=3)
    assert isinstance(results, list)
    assert len(results) > 0
    found = any(any(word in r[0].lower() for word in query.split()) for r in results)
    assert found
