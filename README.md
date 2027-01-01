# UFO Cred — Mission Control v1 🛸
Streamlit Application with Interactive Dashboard Utilizing Data from UFO File Releases at War.gov/UFO  

## Features

## Required Technologies
Python 3.14+

## Required Packages  
streamlit>=1.36  
pandas>=2.0  
plotly>=5.20  
numpy>=1.24  
scipy>=1.10  
matplotlib>=3.7  
seaborn>=0.12  
scikit-learn>=1.3  
hdbscan>=0.8  
pdfplumber  
opencv-python  

## Installation
For local installation, download files and open folder with your desired terminal and run script (example for Windows PowerShell users):
```
python -m venv .venv
```
Activate the environment:
```
.\.venv\Scripts\Activate.ps1
```
Finally, install packages from requirements in root folder:
```
pip install requirements.txt
```


## Functional Modules

- Live evidence inventory from `data/` recursively (JPG, JPEG, PNG, PDF, MP4)
- Mission Control KPI tiles, media donut chart, recent evidence preview
- Evidence Explorer search/filter, image and video preview
- Visualization inventory bar chart, CSV export, Settings/refresh
- Stylized sidebar and hero imagery per design

## Pending Modules

- Credibility scores, model evaluation, anomaly detection, clustering
- Sightings geocoding and real-world map pins
- Temporal sightings dataset and forecasting
- Persistent file IDs for production

## Project Notes

**"Counts" currently represent number of files, not sightings.** File IDs are generated from sorted paths and may change when files are added or removed.
