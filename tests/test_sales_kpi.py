"""
Test module for sales_kpi module.

This module contains unit tests for the sales KPI functions.
"""

import pytest
import pandas as pd
import os
import sys

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from sales_kpi import total_sales, sales_by_category, average_sales, load_sales_data


class TestLoadSalesData:
    """Test cases for load_sales_data function."""

    def test_load_sales_data_returns_dataframe(self):
        """Test that load_sales_data returns a DataFrame."""
        df = load_sales_data()
        assert isinstance(df, pd.DataFrame)

    def test_load_sales_data_has_correct_columns(self):
        """Test that the loaded data has the expected columns."""
        df = load_sales_data()
        expected_columns = ['date', 'product', 'category', 'quantity', 'price']
        assert list(df.columns) == expected_columns

    def test_load_sales_data_has_20_records(self):
        """Test that the loaded data has 20 records."""
        df = load_sales_data()
        assert len(df) == 20


class TestTotalSales:
    """Test cases for total_sales function."""

    def test_total_sales_returns_float(self):
        """Test that total_sales returns a float."""
        result = total_sales()
        assert isinstance(result, (float, int))

    def test_total_sales_is_positive(self):
        """Test that total_sales returns a positive value."""
        result = total_sales()
        assert result > 0

    def test_total_sales_calculated_correctly(self):
        """Test that total_sales is calculated correctly."""
        df = load_sales_data()
        df['total'] = df['quantity'] * df['price']
        expected = df['total'].sum()
        result = total_sales()
        assert result == expected


class TestSalesByCategory:
    """Test cases for sales_by_category function."""

    def test_sales_by_category_returns_dict(self):
        """Test that sales_by_category returns a dictionary."""
        result = sales_by_category()
        assert isinstance(result, dict)

    def test_sales_by_category_has_categories(self):
        """Test that sales_by_category returns expected categories."""
        result = sales_by_category()
        expected_categories = {'Electronics', 'Furniture', 'Stationery'}
        assert set(result.keys()) == expected_categories

    def test_sales_by_category_values_are_positive(self):
        """Test that all category sales values are positive."""
        result = sales_by_category()
        for category, sales in result.items():
            assert sales > 0

    def test_sales_by_category_calculated_correctly(self):
        """Test that sales_by_category is calculated correctly."""
        df = load_sales_data()
        df['total'] = df['quantity'] * df['price']
        expected = df.groupby('category')['total'].sum().to_dict()
        result = sales_by_category()
        assert result == expected


class TestAverageSales:
    """Test cases for average_sales function."""

    def test_average_sales_returns_float(self):
        """Test that average_sales returns a float."""
        result = average_sales()
        assert isinstance(result, (float, int))

    def test_average_sales_is_positive(self):
        """Test that average_sales returns a positive value."""
        result = average_sales()
        assert result > 0

    def test_average_sales_calculated_correctly(self):
        """Test that average_sales is calculated correctly."""
        df = load_sales_data()
        df['total'] = df['quantity'] * df['price']
        expected = df['total'].mean()
        result = average_sales()
        assert result == expected


class TestKPIConsistency:
    """Test cases for consistency between KPIs."""

    def test_total_sales_equals_sum_of_category_sales(self):
        """Test that total sales equals sum of all category sales."""
        total = total_sales()
        category_sales = sales_by_category()
        sum_of_categories = sum(category_sales.values())
        assert total == sum_of_categories

    def test_average_sales_less_than_max_transaction(self):
        """Test that average sales is less than maximum transaction."""
        avg = average_sales()
        df = load_sales_data()
        df['total'] = df['quantity'] * df['price']
        max_transaction = df['total'].max()
        assert avg < max_transaction

    def test_average_sales_greater_than_min_transaction(self):
        """Test that average sales is greater than minimum transaction."""
        avg = average_sales()
        df = load_sales_data()
        df['total'] = df['quantity'] * df['price']
        min_transaction = df['total'].min()
        assert avg > min_transaction
