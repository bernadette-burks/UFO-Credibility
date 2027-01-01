# Filename: /src/train.py
# Project: UFO Credibility Analysis
# Author: Bernadette Burks
# Created: July 14, 2026
# Description: Training Logic for UFO Credibility Analysis Project


# Import Libraries and Modules to Script
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier, IsolationForest
from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline
from hdbscan import HDBSCAN
from sklearn.mixture import GaussianMixture
import pickle

# Define Function to Load Engineered Features from Pickle
def load_features(path):
    df = pd.read_pickle(path)
    return df

# Load Engineered Features From Pickle for Credibility Model Training
df = load_features("data/engineered_features.pkl")
X = df.drop("credibility", axis=1)
y = df["credibility"]

# Split Data into Training and Testing Sets
X_train, X_test, y_train, y_test = train_test_split(
    X, # Features for Training
    y, # Target Variable for Training
    test_size=0.2, # 20% of data for testing
    random_state=42 # Random state for reproducibility
)

# Create Models by Category: Anomaly Detection, Clustering, Credibility, and Forecasting

# Anomaly Detection Models:
if_model = IsolationForest(n_estimators=100, contamination=0.1, random_state=42)

# Clustering Models:
kmc_model = KMeans(n_clusters=5, random_state=42)
gmm_model = GaussianMixture(n_components=5, random_state=42)
hdbs_model = HDBSCAN(min_cluster_size=5, min_samples=1, cluster_selection_epsilon=0.5)

# Credibility Models:
rf_model = RandomForestClassifier(random_state=42)
lr_model = Pipeline([("scaler", StandardScaler()), ("classifier", LogisticRegression(random_state=42))])
gb_model = GradientBoostingClassifier(random_state=42)

# Forecast Models:
# TBD

# Fit Each Model to Training Data
if_model.fit(X_train)
kmc_model.fit(X)
gmm_model.fit(X)
hdbs_model.fit(X)
rf_model.fit(X_train, y_train)
lr_model.fit(X_train, y_train)
gb_model.fit(X_train, y_train)

# Define Function to Save Trained Models
def save_model(model, filepath):
    """Saves a given machine learning model to a specified file path."""
    with open(filepath, "wb") as file:
        pickle.dump(model, file)

# Save Trained Models as Pickles
save_model(if_model, "models/anomaly/isolation_forest_model.pkl")
save_model(kmc_model, "models/clustering/kmeans_model.pkl")
save_model(gmm_model, "models/clustering/gaussian_mixture_model.pkl")
save_model(hdbs_model, "models/clustering/hdbscan_model.pkl")
save_model(rf_model, "models/credibility/random_forest_model.pkl")
save_model(lr_model, "models/credibility/logistic_regression_model.pkl")
save_model(gb_model, "models/credibility/gradient_boosting_model.pkl")

# Make Predictions on Test Data Using Trained Models
if_predictions = if_model.predict(X_test)
kmc_labels = kmc_model.predict(X)
gmm_labels = gmm_model.predict(X)
hdbs_labels = hdbs_model.labels_
rf_predictions = rf_model.predict(X_test)
lr_predictions = lr_model.predict(X_test)
gb_predictions = gb_model.predict(X_test)

# For Debugging: Print Data Types and Head of Features DataFrame
# print(X.dtypes)
# print(X.head())