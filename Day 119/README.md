# Day 119 – CSV Checker & Cleaner 

## Project Overview

CSV Checker & Cleaner is a Python-based data cleaning application built using Streamlit and Pandas. It allows users to upload CSV files, inspect dataset quality, identify missing values and duplicate records, clean their data, and download the cleaned dataset.

## Features

- Upload CSV files.
- Preview uploaded datasets.
- Display dataset dimensions (rows and columns).
- Analyze missing values in each column.
- Detect duplicate records.
- Remove duplicate rows.
- Handle missing values using different strategies:
  - Leave unchanged.
  - Remove rows containing missing values.
  - Fill numerical missing values using the column mean.
  - Fill categorical missing values using the column mode.
- Preview the cleaned dataset.
- Compare original and cleaned dataset dimensions.
- Download the cleaned dataset as a CSV file.

## Technologies Used

- Python
- Pandas
- Streamlit

## Learning Outcomes

- Reading and processing CSV files using Pandas.
- Understanding missing-value detection.
- Identifying and removing duplicate records.
- Applying data-cleaning techniques.
- Using Streamlit widgets and interactive controls.
- Exporting cleaned datasets as CSV files.

## Limitations

- Supports CSV file uploads only.
- Numerical missing values are filled using the column mean.
- Categorical missing values are filled using the column mode.
- Does not automatically detect every possible data-quality issue, such as inconsistent spelling or incorrect values.