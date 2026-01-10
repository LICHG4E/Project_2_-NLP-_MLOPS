import pandas as pd
from src.preprocessing import preprocess_data
from src.config import PREPROCESSED_CSV_PATH


def test_preprocess_basic():
    df = preprocess_data(PREPROCESSED_CSV_PATH)
    assert isinstance(df, pd.DataFrame)
    assert len(df) > 0
    assert 'item_description' in df.columns
    assert 'part_description' in df.columns


def test_price_columns_numeric():
    df = preprocess_data(PREPROCESSED_CSV_PATH)
    price_cols = [c for c in df.columns if 'price' in c]
    assert len(price_cols) > 0
    for c in price_cols:
        assert pd.api.types.is_numeric_dtype(df[c])


def test_expiry_and_stock_int():
    df = preprocess_data(PREPROCESSED_CSV_PATH)
    if 'expiry_age_(in_month)' in df.columns:
        assert pd.api.types.is_integer_dtype(df['expiry_age_(in_month)'])
    if 'current_stock_level' in df.columns:
        assert pd.api.types.is_integer_dtype(df['current_stock_level'])


def test_strings_filled():
    df = preprocess_data(PREPROCESSED_CSV_PATH)
    object_cols = df.select_dtypes(include='object').columns
    for c in object_cols:
        assert df[c].isnull().sum() == 0


def test_save_preprocessed(tmp_path):
    df = preprocess_data(PREPROCESSED_CSV_PATH)
    out = tmp_path / "out.csv"
    df.to_csv(out, index=False)
    assert out.exists()