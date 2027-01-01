# Filename: /src/preprocessing.py
# Project: UFO Credibility Analysis
# Author: Bernadette Burks
# Created: July 14, 2026
# Description: Preprocessing Logic for UFO Credibility Analysis Project

# Import Libraries and Modules to Script
from data_loader import load_files
from pathlib import Path
from PIL import Image 
import pdfplumber
from cv2 import VideoCapture

# Process Each Image File and Extract Relevant Features
def process_image(file_path):
  
    with Image.open(file_path) as image:
        image.load()
        image_metadata = image.getexif()

        return {
            "width": image.width,
            "height": image.height,
            "pixel-count": image.width * image.height,
            "aspect_ratio": image.width / image.height,
            "mode": image.mode,
            **image_metadata
        }

# Process Each PDF File and Extract Relevant Features
def process_pdf(file_path):

    with pdfplumber.open(file_path) as pdf:

        pdf_metadata = pdf.metadata(file_path)

        return {
        "page_count": len(pdf.pages),
        "word_count": len(pdf.getdata(wordcount=True) if pdf.getdata(wordcount=True) else 0),
        "text_length": len(pdf.getdata(text=True) if pdf.getdata(text=True) else 0),
        **pdf_metadata
    }
    
# Process Each Video File and Extract Relevant Features
def process_video(file_path):
   
    with VideoCapture(file_path) as video:

        video_metadata = VideoCapture(file_path)

        return {
        "width": video.width,
        "height": video.height,
        "duration": video.info.get("duration", None),
        "fps": video.info.get("fps", None),
        "resolution": (video.width, video.height) if video.width and video.height else (None, None),
        **video_metadata
    }

# Compiles the Preprocessing Functions for Each File Type into a Single Function
def process_file(file_path, file_type):

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if file_type == "image":
        return process_image(file_path)

    elif file_type == "pdf":
        return process_pdf(file_path)

    elif file_type == "video":
        return process_video(file_path)
        
    if not file_path.exists():
        raise FileNotFoundError
    
    else:
        raise ValueError(f"Unknown file type: {file_type}")
    

# Main Execution Block for Testing the Preprocessing Functions
if __name__ == "__main__":
    files_df = load_files()
    print(files_df.head())

# Secondary Execution Block for Processing Each File and Storing the Results
processed_records = []

for row in files_df.itertuples():

    processed_features = process_file(
        Path(row.filepath),
        row.file_type
    )

    processed_records.append(processed_features) # Append the processed features to the empty list
    print(f"Processed {row.filename}: {processed_features}")
    print(f"Current processed records: {len(processed_records)}")
    print(processed_records[:5])
    