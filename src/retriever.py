from typing import List, Dict, Any
from config import SIMILARITY_THRESHOLD
from embedding import VectorStore
from bm25_search import BM25Search

class Retriever:
    def __init__(self):
        print("Initializing Retriever...")
        
        self.vector_store = VectorStore()
        self.vector_store.load()

        self.texts = []
        for item in self.vector_store.metadata:
            desc = item.get('item_description') or ""
            part = item.get('part_description') or ""
            model = item.get('model') or ""
            brand = item.get('brand') or ""
            
            full_text = f"{desc} {part} {model} {brand}"
            self.texts.append(full_text)
            
        self.bm25 = BM25Search(self.texts)
        print("Retriever ready.")

    # Hybrid Search Logic:
    # Here we run FAISS ie, the Semantic Search and then check if the best score is high enough.
    #     If score < THRESHOLD, fallback to BM25 (Keyword Search).
    def search(self, query: str, k: int = 5):
        results = self.vector_store.search(query, k)
        top_score = results[0]['search_score'] if results else 0

        if not results or top_score < SIMILARITY_THRESHOLD:
            print(f"Low semantic score ({top_score:.3f}). Switching to BM25...")
            bm25_results = self.bm25.search(query, top_k=k)
            
            formatted_results = []
            for text, score in bm25_results:
                formatted_results.append({
                    "item_description": text, 
                    "search_score": score,
                    "search_type": "BM25 (Keyword)"
                })
            return formatted_results

        for res in results:
            res['search_type'] = "Semantic (FAISS)"
            
        return results

if __name__ == "__main__":
    retriever = Retriever()
    
    print("\n--- Test 1: Semantic Query ---")
    query1 = "Battery 12v"
    results1 = retriever.search(query1)
    for res in results1:
        print(f"[{res['search_type']}] {res.get('item_description')} ({res['search_score']:.3f})")

    print("\n--- Test 2: Tricky/Exact Query ---")
    query2 = "XyZ123 Special Bolt" 
    results2 = retriever.search(query2)
    for res in results2:
        print(f"[{res['search_type']}] {res.get('item_description')} ({res['search_score']:.3f})")