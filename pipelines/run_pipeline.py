import os
import sys

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from pipelines.extract import run as extract_run
from pipelines.transform import run as transform_run
from pipelines.load import run as load_run

def run_pipeline():
    print("\n🚀 STARTING DATA PIPELINE\n")

    try:
        print("1️ --- Extracting data...")
        extract_run()

        print("\n2️ ---Transforming data...")
        transform_run()

        print("\n3️ ---Loading data...")
        load_run()

        print("\nPIPELINE COMPLETED SUCCESSFULLY\n")

    except Exception as e:
        print("\nPIPELINE FAILED")
        print(f"Error: {e}")


if __name__ == "__main__":
    run_pipeline()
    