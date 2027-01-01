# Filename: /src/data_loader.py
# Project: UFO Credibility Analysis
# Author: Bernadette Burks
# Created: July 14, 2026
# Description: Loading and organizing UFO report data for UFO Credibility Analysis project.

# Import Libraries and Modules to Script
from pathlib import Path
import pandas as pd

# Define Base and Subdirectories for Data Organization
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PROCESSED_DIR = BASE_DIR / "processed"
MODEL_DIR = BASE_DIR / "models"
OUTPUT_DIR = BASE_DIR / "outputs"
COLUMNS = ['report_id', 'filename', 'filepath', 'file_type', 'extension', 'size_mb']
TYPES = {'.jpg':'image','.jpeg':'image','.png':'image','.pdf':'pdf','.mp4':'video'}

# For Debugging: Prints the Directory Paths and Their Existence Status (Comment Out in Production)
# print(DATA_DIR)
# print(DATA_DIR.exists())
# print(PROCESSED_DIR)
# print(PROCESSED_DIR.exists())
# print(MODEL_DIR)
# print(MODEL_DIR.exists())
# print(OUTPUT_DIR)
# print(OUTPUT_DIR.exists())

# Load Files from Data Directory and Assign Unique Report IDs
def load_files():
    records = [] # Initialize an empty list to hold file records
    report_id = 1
    for file_path in DATA_DIR.rglob("*"):

        if file_path.is_file():
            extension = file_path.suffix.lower()
            
            if extension in [".jpg", ".jpeg", ".png"]:
                file_type = "image"

            elif extension == ".pdf":
                file_type = "pdf"

            elif extension == ".mp4":
                file_type = "video"

        else:
            continue

        # Append (attach) the file information to the records list
        records.append({
                "report_id": f"UFO_{report_id:06d}", # Formats report ID as UFO_000001, UFO_000002, etc.
                "filename": file_path.name,
                "filepath": file_path.parent.resolve(),
                "file_type": file_type,
                "extension": extension
            })
        
        # Increment the report ID for the next file
        report_id += 1

    return pd.DataFrame(records)

# Sort the DataFrame by File Type and Filename for Better Organization
pd.DataFrame.sort_values(
    by=["file_type", "filename"],
    inplace=True)

# For Debugging: Displays the Newly Sorted DataFrame for Verification
print(pd.DataFrame.head())

# Load Renamed Files and Return as DataFrame
def load_all_files():
    return load_files()

if __name__ == '__main__':
    print(load_files().head())