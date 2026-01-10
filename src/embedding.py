import pandas as pd
import os
from sentence_transformers import SentenceTransformer

df = pd.read_csv(os.path.join('data', 'KL HKL - Spare Part Inventories.csv'))

df['text_for_embedding'] = (
    df['Item Description'].fillna('') + ' ' +
    df['Part Description'].fillna('') + ' ' +
    df['Model'].fillna('') + ' ' +
    df['Brand'].fillna('')
)

model = SentenceTransformer('all-MiniLM-L6-v2')

embeddings = model.encode(df['text_for_embedding'].tolist(), show_progress_bar=True)

print("Embeddings shape:", embeddings.shape)