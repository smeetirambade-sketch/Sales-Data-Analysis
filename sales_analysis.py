
# ==================================================
# SALES DATA ANALYSIS AND BUSINESS INSIGHTS
# ==================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import glob

# Project folder
BASE_FOLDER = r"C:\Users\Smeeti\OneDrive\Desktop\project 2"
DATA_FOLDER = os.path.join(BASE_FOLDER, "data")
CHART_FOLDER = os.path.join(BASE_FOLDER, "charts")

os.makedirs(CHART_FOLDER, exist_ok=True)


# 1. LOAD SALES DATA

def load_data():

    files = glob.glob(os.path.join(DATA_FOLDER, "*.csv"))

    if not files:
        print("No CSV files found!")
        return None

    data_list = []

    for file in files:

        print("Loading:", os.path.basename(file))

        df = pd.read_csv(file, encoding="cp1252")

        data_list.append(df)

    data = pd.concat(data_list, ignore_index=True)

    print("\nDataset loaded successfully!")
    print("Total Records:", len(data))

    return data


# 2. CLEAN DATA

def clean_data(df):

    print("\n========== DATA CLEANING ==========")

    df.columns = df.columns.str.strip()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Convert dates
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

    # Convert numerical columns
    for column in ["Sales", "Profit", "Quantity", "Discount"]:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    # Handle missing sales
    median_sales = df["Sales"].median()

    if pd.isna(median_sales):
        raise ValueError("No valid sales values found.")

    df["Sales"] = df["Sales"].fillna(median_sales)

    # Handle missing product and city
    df["Product Name"] = df["Product Name"].fillna("Unknown")
    df["City"] = df["City"].fillna("Unknown")

    # Remove records with invalid dates
    df = df.dropna(subset=["Order Date"])

    # Create month column
    df["Month"] = df["Order Date"].dt.to_period("M")

    print("Data cleaning completed!")
    print("\nRemaining missing values:")
    print(df.isnull().sum())

    print("\nCleaned Records:", len(df))

    return df


# 3. MONTHLY SALES ANALYSIS

def monthly_sales_analysis(df):

    monthly_sales = df.groupby("Month")["Sales"].sum()

    print("\n========== MONTHLY SALES ==========")
    print(monthly_sales)

    print("\nHighest Sales Month:", monthly_sales.idxmax())
    print("Highest Monthly Sales:", round(monthly_sales.max(), 2))

    plt.figure(figsize=(12, 6))

    plt.plot(
        monthly_sales.index.astype(str),
        monthly_sales.values,
        marker="o"
    )

    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        os.path.join(CHART_FOLDER, "monthly_sales.png")
    )

    plt.show()

    return monthly_sales


# 4. TOP SELLING PRODUCTS

def product_analysis(df):

    product_sales = df.groupby(
        "Product Name"
    )["Sales"].sum().sort_values(ascending=False)

    top_products = product_sales.head(10)

    print("\n========== TOP 10 PRODUCTS ==========")
    print(top_products)

    plt.figure(figsize=(12, 6))

    top_products.sort_values().plot(kind="barh")

    plt.title("Top 10 Selling Products")
    plt.xlabel("Total Sales")
    plt.ylabel("Product Name")
    plt.tight_layout()

    plt.savefig(
        os.path.join(CHART_FOLDER, "top_products.png")
    )

    plt.show()

    return product_sales


# 5. CITY-WISE SALES ANALYSIS

def city_analysis(df):

    city_sales = df.groupby(
        "City"
    )["Sales"].sum().sort_values(ascending=False)

    top_cities = city_sales.head(10)

    print("\n========== TOP 10 CITIES ==========")
    print(top_cities)

    plt.figure(figsize=(12, 6))

    top_cities.sort_values().plot(kind="barh")

    plt.title("Top 10 Cities by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("City")
    plt.tight_layout()

    plt.savefig(
        os.path.join(CHART_FOLDER, "city_sales.png")
    )

    plt.show()

    return city_sales


# 6. BUSINESS INSIGHTS

def business_insights(df, monthly, products, cities):

    print("\n========== BUSINESS INSIGHTS ==========")

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()

    average_sales = df["Sales"].mean()

    print("Total Sales:", round(total_sales, 2))
    print("Total Profit:", round(total_profit, 2))
    print("Total Orders:", total_orders)
    print("Average Sales:", round(average_sales, 2))

    print("\nBest Selling Product:", products.idxmax())

    print("Best Performing City:", cities.idxmax())

    print("Best Sales Month:", monthly.idxmax())

    print("\nBusiness Analysis Completed!")


# 7. MAIN FUNCTION

def main():

    print("======================================")
    print("       SALES DATA ANALYSIS SYSTEM")
    print("======================================")

    # Load dataset
    df = load_data()

    if df is None:
        return

    print("\nOriginal Dataset Shape:", df.shape)

    # Clean dataset
    df = clean_data(df)

    print("\nCleaned Dataset Shape:", df.shape)

    # Save cleaned dataset
    df.to_csv(
        os.path.join(BASE_FOLDER, "cleaned_sales_data.csv"),
        index=False
    )

    # Perform analysis
    monthly = monthly_sales_analysis(df)

    products = product_analysis(df)

    cities = city_analysis(df)

    # Generate business insights
    business_insights(df, monthly, products, cities)

    print("\n======================================")
    print("       PROJECT COMPLETED SUCCESSFULLY")
    print("======================================")


# Execute program
if __name__ == "__main__":
    main()
