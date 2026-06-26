import pandas as pd

from src.config import SALES_CSV, PRODUCTS_CSV, STORES_CSV


def load_csv(file_path, file_name):

    try:
        df = pd.read_csv(file_path)
        return df

    except FileNotFoundError:
        raise FileNotFoundError(f"{file_name} not found at {file_path}")


def print_info(df, name):

    print("\n" + "="*60)
    print(name.upper())
    print("="*60)

    print("Shape :", df.shape)

    print("\nFirst 5 Rows\n")
    print(df.head())

    print("\nMissing Values\n")
    print(df.isnull().sum())


def load_all_data():

    sales_df = load_csv(SALES_CSV, "sales_data.csv")
    products_df = load_csv(PRODUCTS_CSV, "products.csv")
    stores_df = load_csv(STORES_CSV, "stores.csv")

    print_info(sales_df, "Sales Data")
    print_info(products_df, "Products Data")
    print_info(stores_df, "Stores Data")

    return sales_df, products_df, stores_df