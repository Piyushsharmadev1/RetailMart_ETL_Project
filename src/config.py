from pathlib import Path

# Base Project Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Folder Paths
DATA_DIR = BASE_DIR / "data"
DATABASE_DIR = BASE_DIR / "database"
REPORTS_DIR = BASE_DIR / "reports"
SQL_DIR = BASE_DIR / "sql"
OUTPUT_DIR = BASE_DIR / "mergedata"
# Create folders
for folder in [DATA_DIR, DATABASE_DIR, REPORTS_DIR, SQL_DIR, OUTPUT_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

# CSV Files
SALES_CSV = DATA_DIR / "sales_data.csv"
PRODUCTS_CSV = DATA_DIR / "products.csv"
STORES_CSV = DATA_DIR / "stores.csv"

# Database
DB_PATH = DATABASE_DIR / "retail.db"

TABLE_NAME = "retail_sales"