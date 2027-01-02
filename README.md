# Pandas – Data Analysis and Manipulation

## Introduction

Pandas is an open-source Python library used for data analysis, manipulation, and cleaning. It helps us organize, explore, and process structured data efficiently.

## 1. Data Structures in Pandas

### Series
A Series is a one-dimensional labeled data structure that can store values such as integers, floats, and strings.

### DataFrame
A DataFrame is a two-dimensional labeled data structure that organizes data into rows and columns, similar to an Excel spreadsheet.

## 2. Data Import and Export

Pandas supports reading and writing data in different formats:

- CSV
- Excel
- JSON
- SQL
- HTML

## 3. Data Exploration

Data exploration helps us understand the structure and characteristics of a dataset.

- **Head:** Displays the first few rows.
- **Tail:** Displays the last few rows.
- **Shape:** Returns the number of rows and columns.
- **Info:** Provides information about columns and data types.
- **Describe:** Generates summary statistics.
- **Dtypes:** Displays the data type of each column.

## 4. Data Selection and Filtering

Data selection is used to retrieve specific rows and columns from a dataset.

- **Loc:** Selects data using labels.
- **Iloc:** Selects data using integer positions.
- **Filtering:** Retrieves data based on specific conditions.

## 5. Data Cleaning

Data cleaning is the process of identifying and correcting incomplete, duplicate, or incorrect data.

### Handling Missing Values
- **Isnull:** Identifies missing values.
- **Notnull:** Identifies non-missing values.
- **Dropna:** Removes rows or columns containing missing values.
- **Fillna:** Replaces missing values with specified values.

### Handling Duplicate Values
- **Duplicated:** Identifies duplicate rows.
- **Drop_duplicates:** Removes duplicate rows.

## 6. Data Manipulation

Data manipulation involves modifying and organizing data according to requirements.

- **Rename:** Changes column or index names.
- **Drop:** Removes specified rows or columns.
- **Astype:** Converts data into a different data type.
- **Sort_values:** Arranges data in ascending or descending order.
- **Replace:** Replaces specified values.

## 7. Statistical Functions

- **Mean:** Calculates the average value.
- **Median:** Finds the middle value.
- **Mode:** Finds the most frequently occurring value.
- **Sum:** Calculates the total.
- **Min:** Returns the smallest value.
- **Max:** Returns the largest value.
- **Standard Deviation:** Measures the spread of data.
- **Variance:** Measures data variability.

## 8. GroupBy

GroupBy groups data based on one or more columns and performs operations such as sum, mean, count, minimum, and maximum.

## 9. Combining Data

- **Merge:** Combines datasets using common columns or keys.
- **Join:** Combines DataFrames, commonly using their indexes.
- **Concat:** Combines datasets along rows or columns.

## 10. Pivot Table

A pivot table summarizes and reorganizes data for easier analysis and comparison.

## 11. Correlation

Correlation measures the strength and direction of the relationship between numerical variables.

## 12. Apply Function

The Apply function applies a specified function to values along a Series or DataFrame axis.

## 13. Data Visualization

Pandas supports basic visualization through its integration with Matplotlib.

- Line Plot
- Bar Chart
- Pie Chart
- Histogram
- Scatter Plot
- Box Plot

## Advantages of Pandas

- Easy to learn and use.
- Efficient data cleaning and manipulation.
- Supports multiple file formats.
- Simplifies statistical analysis.
- Useful for machine learning preprocessing.
- Integrates with NumPy and Matplotlib.

## Applications of Pandas

- Data Science
- Machine Learning
- Business Analytics
- Financial Data Analysis
- Exploratory Data Analysis (EDA)
- Data Preprocessing

## Learning Outcomes

- Understanding Series and DataFrames.
- Handling missing and duplicate values.
- Performing data filtering and manipulation.
- Combining multiple datasets.
- Performing statistical analysis.
- Preparing datasets for machine learning.

## Author
Ashmi Kushvaha
