import pandas as pd
def transform_data(df):
    try:
        df = df.dropna()

        # Convert date column
        if 'Order Date' in df.columns:
            df['Order Date'] = pd.to_datetime(df['Order Date'])

        # Create new column
        if 'Sales' in df.columns and 'Quantity' in df.columns:
            df['Revenue'] = df['Sales'] * df['Quantity']

        print("Data transformed successfully")
        return df
    except Exception as e:
        print("Error in transformation:", e)
        return df