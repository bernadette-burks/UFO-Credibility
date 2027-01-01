"""
Filename: feature_engineering.py
Author: Bernadette Burks
Created: July 14, 2026
Location: Arundel, ME
Description: This module is responsible for engineering features from the preprocessed UFO report data. It transforms the extracted metadata and features into a format suitable for machine learning models in the UFO Credibility Analysis project.
"""

# Import Libraries and Modules to Script
import pandas as pd
import numpy as np
from pathlib import Path

# Define Feature Engineering Functions for Image Files
def image_features(item):
 
    width = item.get("width", 0)
    height = item.get("height", 0)
    # pixels = np.array(item.get("pixel_data", [])) --- Future enhancement
    megapixels = (width * height) / 1_000_000
    aspect_ratio = width / max(height, 1)
    is_widescreen = 1 if abs(aspect_ratio - 1.777) < 0.05 else 0
    is_landscape = 1 if width > height else 0
    is_high_resolution = 1 if megapixels > 12.0 else 0
    is_low_resolution = 1 if megapixels < 2.0 else 0
    
    if megapixels > 8.0: # Resolution category based on megapixels
        res_cat = "4K_or_higher"
    elif megapixels > 2.0:
        res_cat = "FHD"
    else:
        res_cat = "Low_Res"

    return {
        "img_width": width,
        "img_height": height,
        "image_megapixels": megapixels,
        "aspect_ratio": aspect_ratio,
        "is_widescreen": is_widescreen,
        "is_landscape": is_landscape,
        "is_high_resolution": is_high_resolution,
        "resolution_category": res_cat,
       # "img_mean_intensity": np.mean(pixels) if pixels.size else 0 --- Future enhancement
    }

# Define Feature Engineering Functions for PDF Files
def pdf_features(item):

    text = item.get("text_content", "")
    words = text.split()
    
    return {
        "pdf_page_count": item.get("page_count", 0),
        "pdf_word_count": len(words),
        "pdf_char_count": len(text)
    }

# Define Feature Engineering Functions for Video Files
def video_features(item):

    fps = item.get("fps", 0.0)
    frame_count = item.get("frame_count", 0)
    duration = frame_count / max(fps, 1.0)
    
    return {
        "vid_fps": fps,
        "vid_frame_count": frame_count,
        "vid_duration_sec": duration,
        "vid_avg_brightness": item.get("avg_brightness", 0.0)
    }

# Define Global Feature Engineering Functions - Metadata Context
def metadata_features(item):

    metadata = item.get("metadata", {})
    
    return {
        "has_metadata": 1 if metadata else 0,
        "has_camera": 1 if "camera" in metadata or "make" in metadata else 0,
        "has_editing_software": 1 if "software" in metadata else 0
    }

# Define Global Feature Engineering Functions - Reporting Context
def report_features(item):

    return {
        "days_since_report": item.get("days_since_report", 0),
        "country": item.get("country", "Unknown"),
        "state": item.get("state", "Unknown"),
        "distance_to_nearest_base": item.get("distance_to_nearest_base", 0.0),
        "same_day_media": item.get("same_day_media", 0)
    }

# Define Global Feature Engineering Functions - Anomaly Context
def anomaly_features(item):
    
    return {
        "unusual_patterns": item.get("unusual_flag", 0),
        "outlier_detection": 0.0,
        "mismatched_metadata": 1 if item.get("meta_mismatch") else 0
    }

# Define the Main Pipeline for Feature Engineering
def engineer_features(data):
    """
    Main pipeline function. Accepts either a raw list of processed data dictionaries
    or a string/Path pointing to a pickled file. Returns a structured Pandas DataFrame.
    """
    # If a path string or Path object is passed, read the data from disk
    if isinstance(data, (str, Path)):
        print(f"Loading data from: {data}")
        # data = pd.read_pickle(data) # Load Existing Pickle File (Uncomment for Production)
        return pd.DataFrame()

    records = []
    for item in data:
        file_type = item.get("file_type")
        
        # Base Tracking Features
        row = {
            "file_id": item.get("file_id"), 
            "file_type": file_type
        }
        
        # Extract Type-Specific Features
        if file_type == "image":
            row.update(image_features(item))
        elif file_type == "pdf":
            row.update(pdf_features(item))
        elif file_type == "video":
            row.update(video_features(item))
            
        # Layer on Global Features
        row.update(metadata_features(item))
        row.update(report_features(item))
        row.update(anomaly_features(item))
        
        records.append(row)

    return pd.DataFrame(records)

# Main Execution Block
if __name__ == "__main__":
    print("--- Running Pipeline on Data ---")
    data = []
    df_features = engineer_features(data)
    
    # Fill NaN values with NA strings
    print(df_features.fillna(pd.NA).to_string())
    
    # Script execution message for loading from a file path
    print("\n--- Running Script File Execution ---")
    engineer_features("/ufocred/data/engineered_features.pkl")




