import numpy as np
import pandas as pd
import time
import random
from pathlib import Path
from typing import List, Dict

# Chabeb as always this is done to mitigate the issue foir testing (Please implement in your files as well)
try:
    from src.retriever import Retriever
    from src.config import PREPROCESSED_CSV_PATH
except ImportError:
    from retriever import Retriever
    from config import PREPROCESSED_CSV_PATH

class Evaluator:
    def __init__(self):
        self.retriever = Retriever()

    def sigmoid(self, x, temperature=1.0):
        return 1 / (1 + np.exp(-x / temperature))

    def simulate_user_query(self, row: pd.Series) -> str:
        brand = str(row.get('brand', '')).strip()
        desc_words = str(row.get('item_description', '')).split()
        
        # Pick first 2 words of description if available
        short_desc = " ".join(desc_words[:2]) if desc_words else ""
        
        # Ici, I combine Brand + Short Description
        if brand and brand.lower() != "na":
            query = f"{brand} {short_desc}"
        else:
            query = short_desc

        # I decided to add some noise mainly to simulate typos or extra spaces
        if len(query) > 1 and random.random() < 0.5:
            # Pick a random position in the string (avoiding very start/end if possible)
            idx = random.randint(1, len(query) - 1)

            # 50/50 add a Space OR add a Letter
            if random.random() < 0.5:
                query = query[:idx] + " " + query[idx:]
            else:
                char = random.choice("abcdefghijklmnopqrstuvwxyz")
                query = query[:idx] + char + query[idx:]
            
        return query
    
    def generate_auto_test_set(self, csv_path: str, sample_size: int = 20) -> List[Dict]:
        path = Path(csv_path)
        print(f"Loading test data from: {path}")
        
        # .fillna("") ensures we don't crash on NaN values
        df = pd.read_csv(path).fillna("")
        real_sample_size = min(len(df), sample_size)
        sample = df.sample(n=real_sample_size, random_state=1234)
        
        test_set = []
        for _, row in sample.iterrows():
            
            # Pick first 2 words of description if available, else all of it
            # I did this because I went through the data and I understood that
            # realistically people are going to typ e smth like "Brand X" or "Brand X part"
            # not the whole description. So this is to simulate that behavior. 
            # Later I chose to implement a more advanced logic in simulate_user_query
            query = self.simulate_user_query(row)

            test_set.append({
                "query": query,
                "expected_ids": [str(row['item_code'])]
            })
            
        print(f"Generated {len(test_set)} realistic test cases.")
        return test_set

    # Calculate Metrics
    def calculate_metrics(self, test_set: List[Dict]):
        total_queries = len(test_set)
        recall_at_1 = 0
        recall_at_5 = 0
        reciprocal_ranks = []

        print(f"\nStarting Evaluation on {total_queries} queries")

        for i, case in enumerate(test_set):
            query = case['query']
            expected_ids = [str(uid).lower() for uid in case['expected_ids']]
            results = self.retriever.search(query, k=5)

            # Extract retrieved IDs
            retrieved_ids = []
            top_score = 0
            
            if results:
                top_score = results[0].get('search_score', 0)
                for res in results:
                    # Safely get item_code, default to empty string if missing
                    r_id = str(res.get('item_code', '')).lower()
                    retrieved_ids.append(r_id)

            # Recall
            hits_at_5 = set(expected_ids).intersection(set(retrieved_ids[:5]))
            hits_at_1 = set(expected_ids).intersection(set(retrieved_ids[:1]))

            if hits_at_1: recall_at_1 += 1
            if hits_at_5: recall_at_5 += 1

            # MRR
            rank = 0
            for r, rid in enumerate(retrieved_ids):
                if rid in expected_ids:
                    rank = r + 1
                    break
            
            if rank > 0:
                reciprocal_ranks.append(1.0 / rank)
            else:
                reciprocal_ranks.append(0.0)

            # Print Progress & Calibration (only for first few)
            if i < 3:
                confidence = self.sigmoid(top_score, temperature=0.5)
                is_correct = "Correct" if rank == 1 else "Incorrect"
                print(f"Q: '{query[:30]}...' | Found: {is_correct} | Conf: {confidence:.2%}")

        mrr = np.mean(reciprocal_ranks) if reciprocal_ranks else 0
        
        return {
            "Recall@1": recall_at_1 / total_queries,
            "Recall@5": recall_at_5 / total_queries,
            "MRR": mrr,
        }

if __name__ == "__main__":
    evaluator = Evaluator()

    # Here I chose to make it automatic and random for testing purposes
    auto_test_data = evaluator.generate_auto_test_set("data/preprocessed_spare_parts.csv", sample_size=20)

    metrics = evaluator.calculate_metrics(auto_test_data)

    print("\n" + "="*30)
    print("FINAL EVALUATION REPORT")
    print("="*30)
    for k, v in metrics.items():
        print(f"{k}: {v:.4f}")
    print("="*30)