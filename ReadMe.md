# Customer Segmentation using KMeans Clustering

## Overview
This project performs **customer segmentation** using **unsupervised learning (KMeans clustering)**. 
It groups customers based on key behavioral and demographic attributes: Age, Annual Income, Spending Score, Purchase Frequency, and Online Score. 
Clusters are labeled as **High Spenders** and **Low Spenders** for easy business interpretation.

## Features
- Standardizes input features using **StandardScaler**.
- Finds optimal clusters using the **Elbow Method**.
- Performs **KMeans clustering** and labels clusters.
- Visualizes clusters based on Annual Income vs Spending Score.
- Allows user input to predict which cluster a new customer belongs to.
- Saves a CSV file (`Grouped_Data.csv`) with the cluster assignments.

## Dataset
The project uses a dataset named `Customer_Data.csv` containing:
- CustomerID
- Age
- Annual_Income
- Spending_Score
- Purchase_Frequency
- Online_Score

The processed dataset with cluster labels is saved as `Grouped_Data.csv`.

## How to Use
1. Clone this repository:

```bash
git clone <your-repo-link>
cd customer-segmentation