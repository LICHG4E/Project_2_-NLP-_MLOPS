from pathlib import Path

# These are just the directories to store indexes and metadata
INDEX_DIR = Path("data/index")
FAISS_INDEX_PATH = INDEX_DIR / "spare_parts.index"
METADATA_PATH = INDEX_DIR / "spare_parts_metadata.json"
