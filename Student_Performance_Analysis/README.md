
# Student Performance Analysis

## Overview

An exploratory data analysis project investigating student academic 
performance using statistical methods and data visualization.

This project explores relationships between exam scores, demographic 
factors, and test preparation.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy

## Statistical Analysis

- Descriptive statistics
- Probability distributions
- Skewness and kurtosis
- Correlation and covariance
- Pearson and Spearman correlation
- Hypothesis testing using Welch's t-test

## Data Visualizations

- Histograms and KDE plots
- Scatter plots
- Regression plots
- Pair plots
- Correlation heatmaps
- Box plots
- Grouped bar charts

## Dashboard

![Student Performance Dashboard](visualization/dashboard.png)

## Key Findings

- Reading had the highest average score (69.17), while mathematics
  had the lowest (66.09).
- Reading and writing showed the strongest positive correlation
  (r = 0.95).
- Students who completed test preparation scored approximately
   7.63 points higher on average.
- Welch's t-tests revealed statistically significant differences
  in favour of students who completed test preparation across
  all three subjects.
- These results demonstrate statistical associations rather than
  causal relationships.

## Dataset

[Students Performance in Exams](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)

## Limitations

The analysis identifies statistical associations but does not 
establish causal relationships between student characteristics 
and academic performance.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the individual Python scripts to perform statistical analysis
and generate visualizations.

```bash
python statistics.py
python visualization.py
python dashboard.py
```
