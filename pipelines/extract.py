import requests
import json
import os
import argparse
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")


def fetch_data():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None


def save_raw_data(data):
    """Save raw data to JSON file with timestamp"""
    os.makedirs("data/raw", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = f"data/raw/products_{timestamp}.json"

    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Raw data saved to {file_path}")


def run(dry_run=False):
    print("Starting extraction...")
    data = fetch_data()

    if not data:
        print("No data fetched.")
        return

    print(f"Fetched {len(data)} records.")

    if dry_run:
        print("\n--- DRY RUN (No file will be saved) ---")
        print(json.dumps(data, indent=2))
    else:
        save_raw_data(data)

    print("Extraction completed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mini Batch Pipeline - Extract Step")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print data instead of saving to file"
    )

    args = parser.parse_args()

    run(dry_run=args.dry_run)