from rank_bm25 import BM25Okapi

def make_bm25_model(text_list):
    tokenized = []
    for text in text_list:
        text = str(text)
        tokens = text.lower().split()
        tokenized.append(tokens)
    model = BM25Okapi(tokenized)
    return model, text_list

def bm25_search(model, text_list, query, top_k=5):
    query = str(query)
    query_tokens = query.lower().split()
    scores = model.get_scores(query_tokens)
    scores = list(scores)
    sorted_idx = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    results = []
    for i in sorted_idx[:top_k]:
        if scores[i] > 0:
            results.append((text_list[i], scores[i]))
    return results