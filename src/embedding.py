import json
import faiss
import numpy as np
import pandas as pd
from pathlib import Path
from typing import List, Dict

# I"m solely doing this to avoid circular imports in tests, same logic for the csv location at the bottom.
try:
    from src.embeddings import encode_texts
except ImportError:
    from embeddings import encode_texts

class VectorStore:
    def __init__(self, index_path: str = "data/embedding/faiss_index.bin", metadata_path: str = "data/embedding/metadata.json"):
        self.index_path = Path(index_path)
        self.metadata_path = Path(metadata_path)
        self.index = None
        self.metadata = []

    def build_from_texts(self, texts: List[str], metadata: List[Dict]):
        print(f"Encoding {len(texts)} items...")
        embeddings = encode_texts(texts)
        
        self.index = faiss.IndexFlatIP(embeddings.shape[1])
        self.index.add(embeddings)
        self.metadata = metadata
        print(f"Done! Indexed {self.index.ntotal} items.")

    def save(self):
        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(self.index_path))
        with open(self.metadata_path, "w", encoding="utf-8") as f:
            json.dump(self.metadata, f, indent=2)
        print(f"Saved index to {self.index_path}")

    def load(self):
        if not self.index_path.exists():
            print("No existing index found.")
            return

        self.index = faiss.read_index(str(self.index_path))
        with open(self.metadata_path, "r", encoding="utf-8") as f:
            self.metadata = json.load(f)
        print(f"Loaded index with {len(self.metadata)} items.")

    def search(self, query: str, k: int = 5) -> List[Dict]:
        if not self.index:
            raise ValueError("Index is empty!")

        query_vec = encode_texts(query)
        scores, indices = self.index.search(query_vec, k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < 0: continue
            item = self.metadata[idx].copy()
            item['search_score'] = float(score)
            results.append(item)
        return results

def prepare_data(df: pd.DataFrame):
    df = df.fillna("")
    texts = (
        df["item_description"] + " " + 
        df["part_description"] + " " + 
        df["model"] + " " + 
        df["brand"]
    ).tolist()
    metadata = df.to_dict(orient="records")
    return texts, metadata

if __name__ == "__main__":
    csv_filename = "preprocessed_spare_parts.csv"
    csv_path = Path("data") / csv_filename

    print(f"Reading {csv_path}...")
    df = pd.read_csv(csv_path)
    texts, meta = prepare_data(df)

    store = VectorStore()
    store.build_from_texts(texts, meta)
    store.save()
    
    print("\nTesting Search...")
    test_query = "Battery 12v"
    print(f"Query: '{test_query}'")
    
    results = store.search(test_query, k=3)
    
    for i, res in enumerate(results):
        print(f"{i+1}. [{res['search_score']:.4f}] {res['item_description']} ({res['brand']})")