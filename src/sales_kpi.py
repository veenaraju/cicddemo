"""
Sales KPI Module

This module provides functions to calculate key performance indicators
from sales data stored in a CSV file.
"""

import pandas as pd
import os


def load_sales_data():
    """
    Load sales data from CSV file.

    Returns:
        pd.DataFrame: DataFrame containing sales data

    Raises:
        FileNotFoundError: If the sales.csv file does not exist
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    data_path = os.path.join(parent_dir, 'data', 'sales.csv')

    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Sales data file not found at {data_path}")

    return pd.read_csv(data_path)


def total_sales():
    """
    Calculate the total sales amount.

    Returns:
        float: Total sales amount (quantity * price for all records)

    Example:
        >>> total_sales()
        12345.67
    """
    df = load_sales_data()
    df['total'] = df['quantity'] * df['price']
    return df['total'].sum()


def sales_by_category():
    """
    Calculate total sales grouped by category.

    Returns:
        dict: Dictionary with categories as keys and total sales as values

    Example:
        >>> sales_by_category()
        {'Electronics': 5000.0, 'Furniture': 1500.0, 'Stationery': 500.0}
    """
    df = load_sales_data()
    df['total'] = df['quantity'] * df['price']
    category_sales = df.groupby('category')['total'].sum()
    return category_sales.to_dict()


def average_sales():
    """
    Calculate the average sales amount per transaction.

    Returns:
        float: Average sales amount per transaction

    Example:
        >>> average_sales()
        123.45
    """
    df = load_sales_data()
    df['total'] = df['quantity'] * df['price']
    return df['total'].mean()


if __name__ == "__main__":
    print("Sales KPI Dashboard")
    print("=" * 30)
    print(f"Total Sales: ${total_sales():.2f}")
    print(f"Average Sales per Transaction: ${average_sales():.2f}")
    print("\nSales by Categories:")
    for category, sales in sales_by_category().items():
        print(f"  {category}: ${sales:.2f}")
