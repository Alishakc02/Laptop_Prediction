# Laptop Price Prediction

A machine learning project that predicts laptop prices based on hardware specifications and other laptop features.

The project covers the complete machine learning workflow, including data cleaning, exploratory data analysis, feature engineering, data preprocessing, model training, evaluation, and model export.

---

## Project Overview

Laptop prices vary depending on several factors such as RAM, processor, storage, display resolution, GPU, operating system, weight, and laptop type.

The goal of this project is to analyze these features and build machine learning regression models that can predict the price of a laptop.

---

## Objectives

- Clean and preprocess the laptop dataset
- Perform exploratory data analysis (EDA)
- Analyze relationships between laptop features and price
- Perform feature engineering
- Convert categorical features into numerical features
- Train different machine learning regression models
- Compare model performance using R² Score and MAE
- Select an effective model for laptop price prediction
- Export the trained model for future use

---

## Dataset

The project uses a laptop dataset containing information about laptop specifications and their prices.

### Important Features

- Company
- TypeName
- Inches
- RAM
- Weight
- Touchscreen
- IPS Display
- Screen Resolution
- CPU
- GPU
- Operating System
- Storage
- Price

---

## Data Preprocessing

The dataset was cleaned and prepared before applying machine learning algorithms.

The preprocessing steps include:

- Removing unnecessary columns
- Checking duplicate values
- Checking missing values
- Converting RAM from text to numerical values
- Converting Weight into numerical values
- Extracting touchscreen information
- Extracting IPS display information
- Processing screen resolution
- Calculating PPI (Pixels Per Inch)
- Extracting CPU brand
- Extracting GPU brand
- Simplifying operating system categories
- Converting storage information into separate HDD, SSD, Hybrid, and Flash Storage features

---

## Feature Engineering

Several new features were created from the original dataset.

### Screen Resolution

The screen resolution was separated into:

- X resolution
- Y resolution

### PPI

Pixel density was calculated using screen resolution and screen size.

### Touchscreen

A binary feature was created:
1 → Touchscreen
0 → Non-touchscreen

### IPS Display

A binary feature was created:


1 → IPS display
0 → Non-IPS display    


Then add:


---

## Exploratory Data Analysis

Exploratory data analysis was performed to understand the dataset and identify relationships between different features.

The visualizations include:

- Distribution plots
- Bar plots
- Scatter plots
- Box plots
- Correlation heatmap

The correlation heatmap was used to analyze the relationship between numerical features and laptop price.

---

## Machine Learning Models

The following regression models were tested:

- Linear Regression
- Ridge Regression
- Lasso Regression
- K-Nearest Neighbors Regression
- Decision Tree Regression
- Support Vector Regression
- Random Forest Regression
- XGBoost Regression

---

## Model Evaluation

The models were evaluated using:

### R² Score

Measures how well the model explains the variation in laptop prices.

Higher values generally indicate better performance.

### Mean Absolute Error (MAE)

Measures the average absolute difference between actual and predicted prices.

Lower values indicate better performance.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Jupyter Notebook
- PyCharm

---

## Project Structure


Laptop_Prediction/
│
├── data/
│   └── laptop_data.csv
│
├── notebooks/
│   └── laptop-price-prediction.ipynb
│
├── models/
│   └── pipe.pkl
│
├── .gitignore
├── requirements.txt
├── README.md
└── main.py

```text
1 → Touchscreen
0 → Non-touchscreen

---
Updated for Pull Shark badge

Another small update
