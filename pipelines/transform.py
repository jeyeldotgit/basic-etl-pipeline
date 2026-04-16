import pandas as pd
import glob
import os
import argparse


def get_latest_file():
    """Get the latest file from the raw data directory"""
    path= os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
    files = glob.glob(os.path.join(path, '*.json'))
    if not files:
        print("No raw data files found.")
        return None
    latest_file = max(files, key=os.path.getctime)
    return latest_file


def load_raw_data(filepath):
    """Load raw data from JSON file into a DataFrame"""
    try:
        df = pd.read_json(filepath)
        print(f"Loaded data from {filepath} with {len(df)} records.")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None
    
def clean_data(df):
    """Clean and structure the product data"""
    products_df = df.copy() # Create a copy to avoid modifying the original DataFrame
    
    # Basic Cleaning and dedup
    products = products_df[["id", "title", "price", "category"]] # Select relevant columns
    products.rename(columns={"id": "product_id"}, inplace=True)
    products.dropna() # Drop rows with missing values
    
    return products

def extract_ratings(df):
    """Extract nested rating data"""
    ratings = df[["id", "rating"]].copy()

    ratings["rate"] = ratings["rating"].apply(lambda x: x.get("rate") if isinstance(x, dict) else None)
    ratings["count"] = ratings["rating"].apply(lambda x: x.get("count") if isinstance(x, dict) else None)

    ratings = ratings.drop(columns=["rating"])
    ratings = ratings.rename(columns={"id": "product_id"})

    return ratings

def save_processed_data(products, ratings):
    """Save cleaned data"""
    os.makedirs("data/processed", exist_ok=True)

    products.to_csv("data/processed/products.csv", index=False)
    ratings.to_csv("data/processed/ratings.csv", index=False)

    print("Processed data saved.")
    
def run(dry_run=False):
    print("Starting transformation...")

    file_path = get_latest_file()
    
    if not file_path:
        print("No raw data file to process.")
        return
    print(f"Using file: {file_path}")

    df = load_raw_data(file_path)

    products = clean_data(df)
    ratings = extract_ratings(df)

    if dry_run:
        print("\n--- DRY RUN (No files will be saved) ---")
        print("Products DataFrame:")
        print(products.head())
        print("\nRatings DataFrame:")
        print(ratings.head())
    else:
        save_processed_data(products, ratings)

    print("Transformation completed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mini Batch Pipeline - Transform Step")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print data instead of saving to file"
    )

    args = parser.parse_args()

    run(dry_run=args.dry_run)