from rank_bm25 import BM25Okapi
from src.config import PREPROCESSED_CSV_PATH

class BM25Search:
    def __init__(self, text_list):
        tokenized_texts = []
        for text in text_list:
            text = str(text)
            tokens = text.lower().split()
            tokenized_texts.append(tokens)
        self.tokenized_texts = tokenized_texts
        self.model = BM25Okapi(tokenized_texts)
        self.text_list = text_list

    def search(self, query, top_k=5):
        query = str(query)
        query_tokens = query.lower().split()
        scores = self.model.get_scores(query_tokens)
        scores = list(scores)
        sorted_idx = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        results = []
        for i in sorted_idx[:top_k]:
            if scores[i] > 0:
                results.append((self.text_list[i], scores[i]))
        return results