import pandas as pandas
import os

def preprocess_data(csv_file_path):
	data = pandas.read_csv(csv_file_path)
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
		data[column] = data[column].str.strip()
		data[column] = data[column].fillna('na')

	for column in data.columns:
		if 'price' in column:
			data[column] = data[column].astype(str)
			data[column] = data[column].str.replace('MYR', '')
			data[column] = data[column].str.replace(',', '')
			data[column] = data[column].str.replace(' ', '')
			data[column] = pandas.to_numeric(data[column], errors='coerce')
			data[column] = data[column].fillna(0)

	if 'expiry_age_(in_month)' in data.columns:
		data['expiry_age_(in_month)'] = pandas.to_numeric(data['expiry_age_(in_month)'], errors='coerce')
		data['expiry_age_(in_month)'] = data['expiry_age_(in_month)'].fillna(0)
		data['expiry_age_(in_month)'] = data['expiry_age_(in_month)'].astype(int)

	if 'current_stock_level' in data.columns:
		data['current_stock_level'] = pandas.to_numeric(data['current_stock_level'], errors='coerce')
		data['current_stock_level'] = data['current_stock_level'].fillna(0)
		data['current_stock_level'] = data['current_stock_level'].astype(int)
	return data

csv_path = os.path.join('data', 'KL HKL - Spare Part Inventories.csv')
df = preprocess_data(csv_path)
df.to_csv(os.path.join('data', 'preprocessed_spare_parts.csv'), index=False)
print(df.head())
print(df.info())