

import pandas as pd


def clean_sales_data(df):
    print("\n" + "=" * 60)
    print("STEP 3: DATA CLEANING")
    print("=" * 60)

    duplicate_rows = df.duplicated().sum()
    print(f"Duplicate Rows Found : {duplicate_rows}")

    df = df.drop_duplicates()
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    missing_quantity = df["quantity"].isnull().sum()
    print(f"Missing Quantity Values : {missing_quantity}")


    df["quantity"] = df["quantity"].fillna(0).astype(int)


    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    missing_amount = df["amount"].isnull().sum()
    print(f"Rows with Missing Amount : {missing_amount}")

    df = df.dropna(subset=["amount"])

    df["amount"] = df["amount"].astype(float)

  
    df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

    invalid_dates = df["sale_date"].isnull().sum()

    if invalid_dates > 0:
        print(f"Invalid Dates Found : {invalid_dates}")
        df = df.dropna(subset=["sale_date"])

    print(f"Cleaned Data Shape : {df.shape}")

    return df