
from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_to_sql

FILE_PATH = "data/sales.csv"

def run_pipeline():
    df = extract_data(FILE_PATH)

    if df is not None:
        df = transform_data(df)
        load_to_sql(df)

if __name__ == "__main__":
    run_pipeline()