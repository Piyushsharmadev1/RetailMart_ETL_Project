import sqlite3

from src.data_generator import create_sample_data
from src.ingestion import load_all_data
from src.cleaning import clean_sales_data
from src.transformation import transform_data
from src.database import load_to_database, run_sql_queries
from src.reporting import generate_report
from src.reporting import save_report_to_txt


def run_pipeline(regenerate_data=True):
    results = {}

    try:
        if regenerate_data:
            print("STEP 1: Creating sample data")
            create_sample_data()
    except OSError as e:
        print("Error while creating data files:", e)
        return results

    try:
        sales_df, products_df, stores_df = load_all_data()
    except FileNotFoundError as e:
        print("File not found error:", e)
        return results
    except ValueError as e:
        print("Data loading error:", e)
        return results

    try:
        cleaned_sales_df = clean_sales_data(sales_df)
    except KeyError as e:
        print("Cleaning failed due to missing column:", e)
        return results
    except (ValueError, TypeError) as e:
        print("Cleaning failed due to invalid data:", e)
        return results

    try:
        merged_df, stats, city_revenue = transform_data(
            cleaned_sales_df, products_df, stores_df
        )
    except KeyError as e:
        print("Transformation error:", e)
        return results

    try:
        load_to_database(merged_df)
    except sqlite3.Error as e:
        print("Database error:", e)
        return results
    except ValueError as e:
        print("Database load error:", e)
        return results

    try:
        top3_products, store_daily_revenue = run_sql_queries()
    except sqlite3.Error as e:
        print("SQL query error:", e)
        return results

    try:
        report = generate_report(merged_df, city_revenue)
    except Exception as e:
        print("Report generation error:", e)
        return results

    print("\nPIPELINE COMPLETED SUCCESSFULLY\n")

    results = {
        "raw_sales_df": sales_df,
        "products_df": products_df,
        "stores_df": stores_df,
        "cleaned_sales_df": cleaned_sales_df,
        "merged_df": merged_df,
        "revenue_stats": stats,
        "city_revenue": city_revenue,
        "top3_products": top3_products,
        "store_daily_revenue": store_daily_revenue,
        "report": report,
    }

    return results