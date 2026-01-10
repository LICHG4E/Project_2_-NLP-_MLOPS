import pandas as pd
from pathlib import Path
from embedding import VectorStore, prepare_data
from preprocessing import preprocess_data
from bm25_search import BM25Search

try:
    from src.config import PREPROCESSED_CSV_PATH, RAW_CSV_PATH
except ImportError:
    from config import PREPROCESSED_CSV_PATH , RAW_CSV_PATH


# Step 1: Run preprocessing
print("Starting preprocessing...")

raw_data = preprocess_data(str(RAW_CSV_PATH))
raw_data.to_csv(PREPROCESSED_CSV_PATH, index=False)
total_rows = len(raw_data)
print(f"Preprocessing done! We have {total_rows} rows of data.")
print()


# Step 2: Build embeddings
print("Building embeddings...")

preprocessed_data = pd.read_csv(PREPROCESSED_CSV_PATH)
text_list, metadata_list = prepare_data(preprocessed_data)
vector_store = VectorStore()
vector_store.build_from_texts(text_list, metadata_list)
vector_store.save()
total_items = len(text_list)
print(f"Embeddings done! We indexed {total_items} items.")

# Step 3: Build BM25 index
print("Building BM25 index...")

preprocessed_data = pd.read_csv(PREPROCESSED_CSV_PATH)
description_column = preprocessed_data['item_description']
description_list = description_column.astype(str).tolist()
bm25_search = BM25Search(description_list)
total_descriptions = len(description_list)
print(f"BM25 index done! We have {total_descriptions} descriptions.")

