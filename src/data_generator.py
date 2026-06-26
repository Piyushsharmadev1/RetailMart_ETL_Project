import csv
from src.config import SALES_CSV, PRODUCTS_CSV, STORES_CSV


def write_csv(file_path, header, rows):
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def create_products_csv():

    header = ["product_id", "product_name", "category", "price"]

    rows = [
        ["P001","Basmati Rice 5kg","Grocery",650],
        ["P002","Sunflower Oil 1L","Grocery",180],
        ["P003","Wheat Flour 5kg","Grocery",220],
        ["P004","Toor Dal 1kg","Grocery",140],
        ["P005","Bluetooth Earbuds","Electronics",1499],
        ["P006","LED Bulb 9W","Electronics",99],
        ["P007","Cotton T-Shirt","Apparel",499],
        ["P008","Denim Jeans","Apparel",1299],
        ["P009","Face Wash 100ml","Beauty",199],
        ["P010","Shampoo 340ml","Beauty",249],
        ["P011","Notebook Pack of 5","Stationery",150],
        ["P012","Ball Pen Pack of 10","Stationery",60],
        ["P013","Non-stick Pan","Home & Kitchen",899],
        ["P014","Bedsheet Double","Home & Kitchen",799],
        ["P015","Wall Clock","Home & Kitchen",349],
    ]

    write_csv(PRODUCTS_CSV, header, rows)


def create_stores_csv():

    header = ["store_id","store_name","city","region"]

    rows = [
        ["S01","RetailMart Andheri","Mumbai","West"],
        ["S02","RetailMart Connaught Place","Delhi","North"],
        ["S03","RetailMart Koramangala","Bangalore","South"],
        ["S04","RetailMart T Nagar","Chennai","South"],
        ["S05","RetailMart Park Street","Kolkata","East"],
        ["S06","RetailMart Hinjewadi","Pune","West"],
        ["S07","RetailMart Banjara Hills","Hyderabad","South"],
        ["S08","RetailMart Navrangpura","Ahmedabad","West"],
        ["S09","RetailMart Vaishali Nagar","Jaipur","North"],
        ["S10","RetailMart Hazratganj","Lucknow","North"],
        ["S11","RetailMart Sector 17","Chandigarh","North"],
        ["S12","RetailMart Patia","Bhubaneswar","East"],
        ["S13","RetailMart MG Road","Indore","Central"],
        ["S14","RetailMart Boring Road","Patna","East"],
        ["S15","RetailMart Vastrapur","Surat","West"],
    ]

    write_csv(STORES_CSV, header, rows)


def create_sales_csv():

    header = ["sale_id","store_id","product_id","quantity","sale_date","amount"]

    rows = [
        ["T0001","S01","P001",2,"2024-01-05",1300],
        ["T0002","S02","P005","","2024-01-05",1499],
        ["T0003","S03","P007",3,"2024-01-06",""],
        ["T0004","S01","P002",5,"2024-01-06",900],
        ["T0005","S04","P011","","2024-01-07",600],
        ["T0006","S05","P013",1,"2024-01-07",""],
        ["T0007","S06","P009",2,"2024-01-08",398],
        ["T0008","S07","P006","","2024-01-08",990],
        ["T0004","S01","P002",5,"2024-01-06",900],
        ["T0007","S06","P009",2,"2024-01-08",398],
        ["T0011","S10","P010",2,"2024-01-10",""],
        ["T0005","S04","P011","","2024-01-07",600],
        ["T0013","S03","P015",2,"2024-01-11",698],
        ["T0002","S02","P005","","2024-01-05",1499],
        ["T0015","S12","P012",6,"2024-01-12",360],
    ]

    write_csv(SALES_CSV, header, rows)


def create_sample_data():

    create_products_csv()
    create_stores_csv()
    create_sales_csv()

    print("Sample CSV files created successfully.")


if __name__ == "__main__":
    create_sample_data()