from src.pipeline import run_pipeline

def main():
    print("Starting RetailMart ETL Pipeline...")
    run_pipeline(regenerate_data=True)
    print("Pipeline execution finished.")

if __name__ == "__main__":
    main()