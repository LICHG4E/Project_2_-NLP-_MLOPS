from pathlib import Path

# Data directories and files
DATA_DIR = Path("data")
RAW_CSV_PATH = DATA_DIR / "KL HKL - Spare Part Inventories.csv"
PREPROCESSED_CSV_PATH = DATA_DIR / "preprocessed_spare_parts.csv"
EMBEDDINGS_PATH = DATA_DIR / "spare_parts_embeddings.npy"

# These are just the directories to store indexes and metadata
INDEX_DIR = DATA_DIR / "index"
FAISS_INDEX_PATH = INDEX_DIR / "spare_parts.index"
METADATA_PATH = INDEX_DIR / "spare_parts_metadata.json"
SIMILARITY_THRESHOLD = 0.6