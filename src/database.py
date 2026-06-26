import sqlite3
import pandas as pd
import os

from src.config import DB_PATH, TABLE_NAME


# -------------------------------------------------------
# DATABASE CONNECTION
# -------------------------------------------------------
def get_connection():
    """
    Create SQLite connection.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except sqlite3.Error as e:
        raise sqlite3.Error(f"Database Connection Error: {e}")


# -------------------------------------------------------
# LOAD DATA INTO SQLITE
# -------------------------------------------------------
def load_to_database(df):
    """
    Load merged dataframe into SQLite table.
    """

    print("\n" + "=" * 60)
    print("STEP 5 : LOAD DATA TO SQLITE")
    print("=" * 60)

    conn = get_connection()

    try:
        df = df.copy()

        # ensure correct datatype
        df["sale_date"] = df["sale_date"].astype(str)

        # load into SQLite (table auto-created)
        df.to_sql(
            TABLE_NAME,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"{len(df)} rows inserted into '{TABLE_NAME}' successfully.")

    except Exception as e:
        print("Error Loading Data:", e)

    finally:
        conn.close()


# -------------------------------------------------------
# EXECUTE SQL QUERY
# -------------------------------------------------------
def execute_query(query):
    """
    Run SQL query and return result as DataFrame.
    """

    conn = get_connection()

    try:
        return pd.read_sql_query(query, conn)
    finally:
        conn.close()


# -------------------------------------------------------
# READ SQL FILE
# -------------------------------------------------------
def read_sql(file_path):
    """
    Read SQL file and return query string.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


# -------------------------------------------------------
# RUN ALL SQL QUERIES
# -------------------------------------------------------
def run_sql_queries():
    """
    Execute SQL queries from .sql files and print results.
    """

    print("\n" + "=" * 60)
    print("STEP 6 : SQL QUERIES")
    print("=" * 60)

    # ---------------- TOP 3 PRODUCTS ----------------
    print("\nTop 3 Best Selling Products\n")
    top3_query = read_sql(os.path.join("sql", "top3.sql"))
    top3 = execute_query(top3_query)
    print(top3)

    # ---------------- REVENUE PER STORE ----------------
    print("\nRevenue Per Store Per Day\n")
    revenue_query = read_sql(os.path.join("sql", "revenue.sql"))
    revenue = execute_query(revenue_query)
    print(revenue)

    return top3, revenue