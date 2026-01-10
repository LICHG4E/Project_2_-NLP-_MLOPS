import json
import faiss
import pandas as pd
from pathlib import Path
from typing import List, Dict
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
    csv_path = "data/preprocessed_spare_parts.csv"
    print(f"Reading {csv_path}...")
    df = pd.read_csv(csv_path)

    texts, meta = prepare_data(df)

    store = VectorStore()
    store.build_from_texts(texts, meta)
    store.save()