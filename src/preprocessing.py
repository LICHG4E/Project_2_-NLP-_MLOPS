import pandas as pd
import unicodedata
import re
try:
    from src.config import PREPROCESSED_CSV_PATH, RAW_CSV_PATH
except ImportError:
    from config import PREPROCESSED_CSV_PATH, RAW_CSV_PATH

def preprocess_data(csv_file_path):
	data = pd.read_csv(csv_file_path)
	new_columns = []
	for column in data.columns:
		column = column.strip()
		column = column.replace(' ', '_')
		column = column.replace('/', '_')
		column = column.replace('-', '_')
		column = column.lower()
		new_columns.append(column)

	data.columns = new_columns
	data = data.drop_duplicates()

	object_columns = data.select_dtypes(include='object').columns

	for column in object_columns:
		data[column] = data[column].fillna('na')
		data[column] = data[column].apply(lambda x: unicodedata.normalize('NFKD', str(x)))
		data[column] = data[column].apply(lambda x: x.encode('ascii', 'ignore').decode('ascii'))
		data[column] = data[column].str.lower()
		data[column] = data[column].str.strip()
		data[column] = data[column].apply(lambda x: re.sub(r'[^a-z0-9\- ]', '', str(x)))
		data[column] = data[column].apply(lambda x: re.sub(r'\s+', ' ', str(x)))

	for column in data.columns:
		if 'price' in column:
			data[column] = data[column].astype(str)
			data[column] = data[column].str.replace('MYR', '')
			data[column] = data[column].str.replace(',', '')
			data[column] = data[column].str.replace(' ', '')
			data[column] = pd.to_numeric(data[column], errors='coerce')
			data[column] = data[column].fillna(0)

	if 'expiry_age_(in_month)' in data.columns:
		data['expiry_age_(in_month)'] = pd.to_numeric(data['expiry_age_(in_month)'], errors='coerce')
		data['expiry_age_(in_month)'] = data['expiry_age_(in_month)'].fillna(0)
		data['expiry_age_(in_month)'] = data['expiry_age_(in_month)'].astype(int)

	if 'current_stock_level' in data.columns:
		data['current_stock_level'] = pd.to_numeric(data['current_stock_level'], errors='coerce')
		data['current_stock_level'] = data['current_stock_level'].fillna(0)
		data['current_stock_level'] = data['current_stock_level'].astype(int)
	return data


print("Info before preprocessing:")
df_before = pd.read_csv(RAW_CSV_PATH)
print(df_before.info())
df = preprocess_data(RAW_CSV_PATH)
df.to_csv(PREPROCESSED_CSV_PATH, index=False)
print("="*40)
print("Info after preprocessing:")
print(df.info())