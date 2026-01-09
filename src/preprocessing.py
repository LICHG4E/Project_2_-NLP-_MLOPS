
import pandas as pd
import os

def load_and_preprocess(csv_path):
	df = pd.read_csv(csv_path)

	df.columns = [col.strip().replace(' ', '_').replace('/', '_').replace('-', '_') for col in df.columns]

	df = df.drop_duplicates()

	for col in df.select_dtypes(include='object').columns:
		df[col] = df[col].str.strip()
	return df

df = load_and_preprocess(os.path.join('data', 'KL HKL - Spare Part Inventories.csv'))

print("Preprocessed DataFrame:")
print(df.head())
print(df.info())