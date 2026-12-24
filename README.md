# Automated Data Analysis & Visualization Platform

## 1. Project Overview

The Automated Data Analysis & Visualization Platform is an interactive web application developed using Python and Streamlit.

The platform allows users to upload, explore, clean, analyze, preprocess, visualize, and export datasets through a unified interface without writing code.

The application supports CSV and Excel files and dynamically adapts to different dataset structures without requiring modifications to the source code.

The Stack Overflow Developer Survey 2026 dataset was used as the primary dataset during project development.

---

## 2. Problem Statement

Raw datasets often contain missing values, duplicate records, inconsistent text, incorrect data types, invalid values, and outliers.

Preparing and analyzing these datasets manually requires significant time, effort, and programming knowledge.

This project provides a unified platform that simplifies the data analysis process by allowing users to perform data cleaning, statistical analysis, preprocessing, and visualization through an interactive graphical interface.

---

## 3. Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Data encoding and scaling |
| OpenPyXL | Excel file processing |
| HTML and CSS | Downloadable and printable reports |
| Git | Version control |
| GitHub | Repository management and team collaboration |

---

## 4. Application Modules

### 4.1 Dataset Upload

The application allows users to upload datasets directly through the interface.

Features:

- CSV file support.
- Excel file support.
- Excel worksheet selection.
- Automatic dataset loading.
- Original dataset preservation.
- Session state management.
- Dynamic support for different dataset structures.

The original dataset is preserved separately from the working dataset, allowing users to modify their data and restore the original version when needed.

### 4.2 Dashboard

The Dashboard provides an immediate overview of the uploaded dataset.

It displays:

- Total number of rows.
- Total number of columns.
- Total missing values.
- Total duplicate rows.
- Dataset preview.

#### Automatic Data Quality Report — Bonus Feature

The Dashboard automatically generates a data quality report for the current working dataset.

The report includes:

- Dataset dimensions.
- Missing values count.
- Duplicate records count.
- Column data types.
- Non-null values per column.
- Missing values per column.
- Missing values percentage.
- Unique values per column.
- Missing values visualization.

The report reuses existing data analysis and cleaning functionality without introducing additional libraries or analysis algorithms.

Users can download the quality report as an HTML file, open it in a web browser, and print it or save it as a PDF using the browser's print functionality.

The report automatically reflects changes made to the working dataset during cleaning and preprocessing.

### 4.3 Data Explorer

The Data Explorer allows users to understand the structure and contents of their datasets before performing further analysis.

Features:

- Display first and last dataset records.
- Display column names and data types.
- Identify numerical and categorical columns.
- Display non-null and missing values.
- Display descriptive statistics.

### 4.4 Data Cleaning

The Data Cleaning module provides interactive tools for identifying and correcting data quality problems.

#### 4.4.1 Missing Values Detection

- Identify columns containing missing values.
- Calculate missing values count.
- Calculate missing values percentage.
- Visualize missing values distribution.

#### 4.4.2 Text Standardization

Standardizes inconsistent text values using operations such as:

- Removing leading and trailing spaces.
- Removing unnecessary internal spaces.
- Converting text to lowercase.
- Converting text to uppercase.
- Converting text to title case.

#### 4.4.3 Missing Value Placeholders

Identifies placeholder values that represent missing information and allows users to replace them with actual missing values.

Examples include:

- N/A
- Unknown
- Not Available
- Empty strings

#### 4.4.4 Value Replacement

Allows users to replace selected incorrect or inconsistent values with appropriate values.

Features:

- Column selection.
- Existing value inspection.
- Replacement value selection.
- Preview before applying changes.

#### 4.4.5 Data Type Conversion

Allows users to convert columns into appropriate data types.

Supported conversions include:

- Numeric.
- Integer.
- Float.
- String.
- Category.
- Datetime.

The application identifies values that cannot be converted successfully and allows users to review the conversion before applying it.

#### 4.4.6 Invalid Values Handling

Allows users to define validation rules for numerical and categorical columns.

Features:

- Minimum value validation.
- Maximum value validation.
- Numerical range validation.
- Allowed categorical values.
- Forbidden categorical values.
- Replace invalid values with missing values.
- Replace invalid values with a specified value.
- Remove affected rows.

#### 4.4.7 Duplicate Detection and Removal

Identifies duplicate records using either all columns or selected columns.

Users can:

- Inspect duplicate records.
- Keep the first occurrence.
- Keep the last occurrence.
- Remove all occurrences of duplicate records.

#### 4.4.8 Outlier Detection

Detects numerical outliers using the Interquartile Range (IQR) method.

The application calculates:

- First quartile (Q1).
- Third quartile (Q3).
- Interquartile range (IQR).
- Lower boundary.
- Upper boundary.

The detected outliers are displayed using tables and box plots.

Outliers are identified for inspection rather than automatically removed.

#### 4.4.9 Multi-Response Handling

Handles columns containing multiple values within a single cell.

For example:

`Python;SQL;Java`

Features:

- Custom separator selection.
- Whitespace removal.
- Optional repeated response removal.
- Response frequency analysis.
- Preserve multiple responses.
- Separate responses into individual rows.

#### 4.4.10 Final Cleaning Validation

Evaluates the dataset after cleaning operations.

It compares the original and current datasets based on:

- Number of rows.
- Number of columns.
- Missing values.
- Duplicate records.
- Column data types.
- Unique values.
- Added or removed columns.

The module also allows users to restore the original dataset.

### 4.5 Exploratory Data Analysis (EDA)

The EDA module allows users to explore statistical characteristics, distributions, and relationships within their datasets.

#### 4.5.1 Descriptive Statistics

Provides statistical summaries for numerical and categorical columns.

Numerical statistics include:

- Count.
- Mean.
- Median.
- Mode.
- Standard deviation.
- Variance.
- Minimum.
- Maximum.
- Range.
- Quartiles.
- Interquartile range.

Categorical statistics include:

- Unique values.
- Mode.
- Frequency.
- Missing values.

#### 4.5.2 Frequency Distribution

Analyzes the frequency and percentage of values within selected columns.

The module supports both single-response and multi-response columns.

Results are displayed using frequency tables and bar charts.

#### 4.5.3 Group-by Aggregation

Groups data according to a selected column and performs statistical operations on a selected numerical column.

Supported operations:

- Count.
- Mean.
- Median.
- Sum.
- Minimum.
- Maximum.

#### 4.5.4 Correlation Analysis

Calculates Pearson correlation coefficients between selected numerical columns.

Results are displayed using:

- Correlation matrix.
- Correlation heatmap.

#### 4.5.5 Column Relationships

Analyzes relationships between two selected columns according to their data types.

| Column Types | Analysis Method |
|---|---|
| Numerical and Numerical | Scatter plot |
| Numerical and Categorical | Grouped mean |
| Categorical and Categorical | Cross-tabulation |

### 4.6 Data Visualization

The Data Visualization module provides interactive tools for creating charts based on user-selected columns.

All visualizations are generated using Matplotlib and Seaborn.

#### 4.6.1 Histogram

Displays the distribution of numerical values.

#### 4.6.2 Bar Chart

Displays the frequency of selected values and supports multi-response columns.

#### 4.6.3 Pie Chart

Displays the proportional distribution of categorical values.

#### 4.6.4 Box Plot

Displays numerical distributions, quartiles, medians, and potential outliers.

#### 4.6.5 Scatter Plot

Visualizes relationships between two numerical variables.

#### 4.6.6 Line Chart

Displays trends and relationships between numerical variables using aggregated values.

#### 4.6.7 Correlation Heatmap

Visualizes correlation coefficients between selected numerical columns.

#### 4.6.8 Chart Download

Allows users to download generated visualizations as high-resolution PNG images.

### 4.7 Data Preprocessing

The Data Preprocessing module prepares datasets for further analysis and potential machine learning applications.

#### 4.7.1 Missing Values Handling

Provides different methods for handling missing values.

Supported methods include:

- Mean imputation.
- Median imputation.
- Mode imputation.
- Constant value replacement.
- Remove rows containing missing values.
- Remove selected columns.

For numeric columns, the app recommends a method based on skewness:

| Skewness            | Recommendation |
|---------------------|----------------|
| Between -1 and 1    | Mean           |
| Below -1 or above 1 | Median         |


#### 4.7.2 Label Encoding

Converts ordered categorical values into numerical representations using OrdinalEncoder.

Example:

| Satisfaction | Encoded Value |
|---|---:|
| Low | 0 |
| Medium | 1 |
| High | 2 |

Users can define the appropriate category order before applying encoding.

#### 4.7.3 One-Hot Encoding

Converts categorical columns into separate binary columns using Pandas.

This method is suitable for categorical variables without a natural order.

#### 4.7.4 Multi-Hot Encoding

Converts multi-response categorical columns into separate binary columns using MultiLabelBinarizer.

Example:

| Languages | Python | SQL | Java |
|---|---:|---:|---:|
| Python;SQL | 1 | 1 | 0 |
| Java;Python | 1 | 0 | 1 |
| SQL | 0 | 1 | 0 |

Unlike separating responses into individual rows, multi-hot encoding preserves the original number of records.

#### 4.7.5 Standardization

Uses StandardScaler to transform numerical features to have approximately zero mean and unit standard deviation for nonconstant features.

This reduces differences in scale between numerical variables.

#### 4.7.6 Normalization

Uses MinMaxScaler to transform numerical values into a range between 0 and 1.

#### 4.7.7 Final Preprocessing Validation

Evaluates the dataset after preprocessing operations.

Features:

- Compare original and processed dataset dimensions.
- Identify remaining missing values.
- Identify duplicate records.
- Identify infinite values.
- Inspect column data types.
- Display numerical feature statistics.
- Preview the processed dataset.

### 4.8 Export & Download

Allows users to download the current working dataset and generated reports.

| Export Type | File Format |
|---|---|
| Processed Dataset | CSV |
| Processed Dataset | Excel |
| Analysis Report | HTML |
| Data Quality Report | HTML |
| Visualizations | PNG |

The analysis report contains:

- Dataset overview.
- Missing values count.
- Duplicate records count.
- Numerical and categorical column counts.
- Column information.
- Descriptive statistics.
- Dataset preview.

The quality report additionally includes the detailed Column Quality Summary.

Both HTML reports can be opened in a web browser and printed or saved as PDF using Ctrl + P.

---

## 5. Application Workflow

```text
Dataset Upload
      |
      v
Dashboard & Automatic Data Quality Report
      |
      v
Data Explorer
      |
      v
Data Cleaning
      |
      v
Exploratory Data Analysis
      |
      v
Data Preprocessing
      |
      v
Data Visualization
      |
      v
Final Validation
      |
      v
Export & Download
```

The application follows a flexible data analysis workflow:

1. Upload a CSV or Excel dataset.
2. Review the Dashboard and Automatic Data Quality Report.
3. Explore the dataset structure and characteristics.
4. Identify and correct data quality problems.
5. Perform exploratory data analysis.
6. Apply appropriate preprocessing techniques.
7. Generate visualizations.
8. Validate the final dataset.
9. Download the processed dataset, reports, and visualizations.

Users can navigate between modules according to their analysis requirements.

---

## 6. Installation and Execution

### 6.1 Prerequisites

Make sure the following software is installed:

- Python.
- Git.
- Visual Studio Code or another Python development environment.

### 6.2 Clone the Repository

```bash
git clone https://github.com/rahmaaref/Automated-Data-Analysis-Platform.git
```

Navigate to the project directory:

```bash
cd Automated-Data-Analysis-Platform
```

### 6.3 Create a Virtual Environment

```bash
python -m venv venv
```

### 6.4 Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 6.5 Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6.6 Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

### 6.7 Using the Application

1. Upload a CSV or Excel dataset.
2. Select the required module from the sidebar.
3. Choose the columns and operations.
4. Review the generated results.
5. Apply changes when required.
6. Download the final dataset or generated reports.

---

## 7. Project Advantages

- User-friendly graphical interface.
- Supports different CSV and Excel datasets.
- Dynamic column selection without hardcoded dataset-specific columns.
- Combines data cleaning, analysis, preprocessing, and visualization in one platform.
- Preserves the original dataset.
- Provides previews before applying data transformations.
- Supports single-response and multi-response data.
- Provides configurable statistical analysis.
- Supports downloadable datasets and visualizations.
- Generates automatic data quality reports.
- Provides downloadable and printable HTML reports.
- Uses modular and maintainable source code.
- Supports collaborative development through Git and GitHub.


---

## 8. Team Members

| Team Member | Responsibility |
|---|---|
| Rahma Nasreldin | Data Cleaning |
| Zolfa Mohamed | Exploratory Data Analysis |
| Reham Ahmed | Data Preprocessing |
| Sandra Samy | Data Visualization |

### Academic Information

- **University:** Assiut National University
- **Faculty:** Computers and Artificial Intelligence
- **Course:** Software Quality Assurance
- **Instructor:** Eng. Fares Ahmed
- **Academic Year:** 2026/2027

### GitHub Repository

https://github.com/rahmaaref/Automated-Data-Analysis-Platform

---

Developed as an academic project for automated data analysis and visualization.
