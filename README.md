# Kepler Stellar Data Analysis

## Overview
This project analyzes stellar parameters from NASA's Kepler mission. Using Python, it explores the **mass, radius, and temperature of stars**, and visualizes patterns with **histograms, KDE plots, scatter plots, and correlation heatmaps**.  

The analysis is **important for exoplanet research**, helping to understand stellar characteristics and support transit-based planet detection.

---

## Dataset
- Source: [Kaggle - Kepler & TESS Exoplanet Data](https://www.kaggle.com/datasets/vijayveersingh/kepler-and-tess-exoplanet-data)  
- File used: `kepler_stellar.csv`  
- Key columns: `radius`, `mass`, `teff` (effective temperature)

---

## Features
- Cleaned dataset: removed missing or invalid values
- Histograms & density plots for stellar radius and mass
- Mass vs Temperature scatter plot (H-R diagram style)
- Correlation heatmap for stellar parameters

---

## Usage

1. Clone the repo:
```bash
git clone https://github.com/<your-username>/kepler-stellar-analysis.git
cd kepler-stellar-analysis
