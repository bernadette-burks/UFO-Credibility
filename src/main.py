# Filename: /src/main.py
# Project: UFO Credibility Analysis
# Author: Bernadette Burks
# Created: July 14, 2026
# Description: Main Entry Point for UFO Credibility Analysis Project

# Import Libraries and Modules to Script
from src.data_loader import load_all_files
from src.preprocessing import process_file
from src.feature_engineering import engineer_features
from src.train import train_anomaly_model, train_credibility_model, train_forecast_model, train_cluster_model, credibility_model, forecast_model, cluster_model, anomaly_model, X_train, y_train    
from src.prediction import predict
from src.utilities import *
import os
import pickle
import streamlit

# Save Raw Dataset Locally as Pickle
def save_dataset(data, path):
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, "wb") as f:
		pickle.dump(data, f)

# Load Files from Project Data Directories
loaded_files = load_all_files(["/ufocred/data/images", "/ufocred/data/pdfs", "/ufocred/data/videos"])

# Preprocess Each File Type and Save Preprocessed Data
preprocessed_data = process_file(loaded_files, "image")  # Example for a single file

# Engineer Features from Preprocessed Data and Save Engineered Features
engineered_features = engineer_features(preprocessed_data)

# Save Engineered Features Dataset Locally as Pickle
save_dataset(engineered_features, "data/engineered_features.pkl")

# Train Each Model Type 
credibility_model = train_credibility_model(credibility_model, X_train, y_train)
forecast_model = train_forecast_model(forecast_model, X_train, y_train)
cluster_model = train_cluster_model(cluster_model, X_train, y_train)
anomaly_model = train_anomaly_model(anomaly_model, X_train, y_train)

# Save Trained Models Locally as Pickles
save_dataset(credibility_model, "models/credibility/credibility_model.pkl")
save_dataset(forecast_model, "models/forecast/forecast_model.pkl")
save_dataset(cluster_model, "models/clustering/cluster_model.pkl")
save_dataset(anomaly_model, "models/anomaly/anomaly_model.pkl")

# Launch Dashboard in Streamlit 
streamlit.run("src/dashboard.py")
