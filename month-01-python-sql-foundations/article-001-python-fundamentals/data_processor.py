# data_processor.py - Your First Data Engineerign Script

import pandas as pd 
from datetime import datetime

def load_data(file_path):
    """
    Load csv data into pandas data frame 
    Args :
        file_path (str): Path to the csv file
    
    Returns:
        pd.DataFrame: Loaded data frame

    """
    print(f"Loading data from {file_path}...")
    df = pd.read_csv(file_path)
    print(f" Loaded {len(df)} rows and {len(df.columns)} columns\n")

    return df

def explore_data(df):
    """
    Perform basic data exploration
    
    Args: 
        df (pd.DataFrame): Input Data Frame 

    """
    print("="*60)
    print("DATA EXPLORATION")
    print("="*60 + "\n")

    # Display first 5 rows
    print("First 5 rows of the data:")
    print(df.head(), "\n")

    # Display data types
    print("Data Types:")
    print(df.dtypes, "\n")

    # Display basic statistics
    print("Basic Statistics:")
    print(df.describe(include='all'), "\n")

    # Check for missing valuies 
    print("Missing Values:")
    print(df.isnull().sum())
    print("\n" + "="*60 + "\n")


def analyze_sales(df):
    """
    Perform sales analysis
    
    Args:
        df (pd.DataFrame): Input Data Frame

    

    """
    print("="*60)
    print("SALES ANALYSIS")
    print("="*60 + "\n")
    
    # Calculate total revenue
    df['revenue'] = df['quantity'] * df['price']

    # total metrics
    total_revenue = df['revenue'].sum()
    total_orders = len(df)
    total_customers = df['customer_id'].nunique()
    total_quantity = df['quantity'].sum()

    print("Overall Sales Metrics:")
    print(f" Total Revenue: ${total_revenue:,.2f}")
    print(f" Total Orders: {total_orders:,} units")
    print(f"Average Order Value : ${total_revenue / total_orders:,.2f}")

    # Product Analysis
    print("\nTop 5 Products by Revenue:")
    product_revenue = df.groupby('product')['revenue'].sum().sort_values(ascending=False).head(5)
    for product_id, revenue in product_revenue.items():
        print(f" Product ID: {product_id} - Revenue: ${revenue:,.2f}")

    # Region Analysis
    print("\nRevenue by Region:")
    region_revenue = df.groupby('region')['revenue'].sum().sort_values(ascending=False).head(5)

    for region, revenue in region_revenue.items():
        print(f" Region: {region} - Revenue: ${revenue:,.2f}")

    # Customer Analysis
    print("\nTop 5 Customers by Revenue:")
    customer_revenue = df.groupby('customer_id')['revenue'].sum().sort_values(ascending=False).head(5)
    for customer_id, revenue in customer_revenue.items():
        print(f" Customer ID: {customer_id} - Revenue: ${revenue:,.2f}")


def save_summary(df, output_file):
    """
    Save summary statistics to a csv file
    
    Args:
        df (pd.DataFrame): Input Data Frame
        output_path (str): Path to save the summary csv file

    """
    print(f"Saving summary to {output_file}...")

    # Create Summary Data Frame 
    # summary = df.groupby('product').agg(
    #     total_revenue=pd.NamedAgg(column='revenue', aggfunc='sum'),
    #     total_quantity=pd.NamedAgg(column='quantity', aggfunc='sum'),
    #     average_price=pd.NamedAgg(column='price', aggfunc='mean')
    # ).reset_index()

    summary = df.groupby('product').agg({
        'quantity': 'sum',
        'revenue': 'sum',
        'customer_id': 'count'
    }).rename(columns={'customer_id': 'order_count'})
    
    summary['avg_order_value'] = summary['revenue'] / summary['order_count']
    summary = summary.sort_values('revenue', ascending=False)

    # Save to CSV
    summary.to_csv(output_file)
    print("Summary saved successfully.\n")

    return summary


    
def main():
    """
    Main function to run data processing steps
    
    """

    print("\n" + "="*60 + "\n")
    print("DATA PROCESSING PIPELINE STARTED")
    print("="*60 + "\n")

    # Step 1: Load Data
    df = load_data("sample_sales.csv")

    # Step 2: Explore Data
    explore_data(df)
    print("\n" + "="*60 + "\n")

    # Step 3: Analyze Sales
    analyze_sales(df)

    # Step 4: Save Summary
    summary = save_summary(df, "sales_summary1.csv")
    print("="*60)
    print("DATA PROCESSING PIPELINE COMPLETED")
    print("="*60 + "\n")
    print("Generated Files")
    print(" - sales_summary1.csv\n")
    print("Execution Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()