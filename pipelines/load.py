import os
import sys
import pandas as pd

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from db.config import engine

def load_products():
    path = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed', 'products.csv')
    df = pd.read_csv(path)
    df.rename(columns={'product_id': 'id'}, inplace=True)
    df.to_sql("products", engine, if_exists="append", index=False)
    print("Loaded products")
    
def load_ratings():
    path = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed', 'ratings.csv')
    df = pd.read_csv(path)
    df.to_sql("ratings", engine, if_exists="append", index=False)
    print("Loaded ratings")
    
def run():
    print("Starting load process...")

    load_products()
    load_ratings()

    print("Data loaded successfully.")


if __name__ == "__main__":
    run()
    