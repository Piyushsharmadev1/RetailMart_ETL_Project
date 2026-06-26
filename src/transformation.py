import pandas as pd
import numpy as np
from src.config import OUTPUT_DIR


def transform_data(sales_df, products_df, stores_df):

    print("\n" + "=" * 60)
    print("STEP 4: DATA TRANSFORMATION")
    print("=" * 60)

    # Merge sales and products
    merged_df = pd.merge(
        sales_df,
        products_df,
        on="product_id",
        how="left"
    )

    # Merge with stores
    merged_df = pd.merge(
        merged_df,
        stores_df,
        on="store_id",
        how="left"
    )

    print("\nMerged DataFrame\n")
    print(merged_df)

    # Calculate total revenue
    merged_df["total_revenue"] = (
        merged_df["quantity"] * merged_df["price"]
    )

    print("\nRevenue Statistics (NumPy)")

    mean_revenue = np.mean(merged_df["total_revenue"])
    max_revenue = np.max(merged_df["total_revenue"])
    min_revenue = np.min(merged_df["total_revenue"])

    print("Mean :", mean_revenue)
    print("Max  :", max_revenue)
    print("Min  :", min_revenue)

    stats = {
        "mean_revenue": mean_revenue,
        "max_revenue": max_revenue,
        "min_revenue": min_revenue
    }

    city_revenue = (
        merged_df
        .groupby("city")["total_revenue"]
        .sum()
        .reset_index()
        .sort_values(
            by="total_revenue",
            ascending=False
        )
    )

    print("\nRevenue By City\n")
    print(city_revenue)

    # ==========================
    # Save Final Merged CSV
    # ==========================
    output_file = OUTPUT_DIR / "final_merged.csv"
    merged_df.to_csv(output_file, index=False)

    print(f"\n Final merged data saved to: {output_file}")

    return merged_df, stats, city_revenue