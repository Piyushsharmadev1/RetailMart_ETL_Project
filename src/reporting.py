import pandas as pd


def build_summary_report(merged_df: pd.DataFrame, city_revenue: pd.DataFrame) -> dict:
    total_transactions = len(merged_df)
    total_revenue = merged_df["total_revenue"].sum()

    top_city_row = city_revenue.iloc[0]
    top_selling_city = top_city_row["city"]
    top_city_revenue = top_city_row["total_revenue"]

    product_revenue = (
        merged_df.groupby("product_name")["total_revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    top_selling_product = product_revenue.index[0]
    top_product_revenue = product_revenue.iloc[0]

    return {
        "total_transactions": total_transactions,
        "total_revenue": total_revenue,
        "top_selling_city": top_selling_city,
        "top_city_revenue": top_city_revenue,
        "top_selling_product": top_selling_product,
        "top_product_revenue": top_product_revenue,
    }


def print_dashboard(report: dict) -> None:
    print("\n" + "=" * 60)
    print("RETAILMART SALES DASHBOARD")
    print("=" * 60)

    print(f"Total Transactions: {report['total_transactions']}")
    print(f"Total Revenue: INR {report['total_revenue']:,.2f}")
    print(f"Top Selling City: {report['top_selling_city']}")
    print(f"City Revenue: INR {report['top_city_revenue']:,.2f}")
    print(f"Top Selling Product: {report['top_selling_product']}")
    print(f"Product Revenue: INR {report['top_product_revenue']:,.2f}")


def print_business_insights(merged_df: pd.DataFrame, city_revenue: pd.DataFrame, report: dict):
    region_revenue = (
        merged_df.groupby("region")["total_revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    category_revenue = (
        merged_df.groupby("category")["total_revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    avg_basket = merged_df["total_revenue"].mean()

    print("\nBusiness Insights:")
    print(
        f"1. {report['top_selling_city']} is the top city contributing "
        f"INR {report['top_city_revenue']:,.0f} revenue."
    )

    print(
        f"2. {category_revenue.index[0]} is the highest revenue category with "
        f"INR {category_revenue.iloc[0]:,.0f}."
    )

    print(
        f"3. {region_revenue.index[0]} is the best performing region in terms of revenue."
    )

    print(f"4. Average transaction value is INR {avg_basket:,.2f}.")


def save_report_to_txt(report):
    with open("reports/summary_report.txt", "w", encoding="utf-8") as file:
        file.write("=== RetailMart Summary Report ===\n\n")
        for k, v in report.items():
            file.write(f"{k}: {v}\n")

    print("Report saved successfully!")


def generate_report(merged_df: pd.DataFrame, city_revenue: pd.DataFrame) -> dict:
    report = build_summary_report(merged_df, city_revenue)
    save_report_to_txt(report)
    print_dashboard(report)
    print_business_insights(merged_df, city_revenue, report)
    return report