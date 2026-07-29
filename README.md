Flipkart Mobile Phones Exploratory Data Analysis (EDA):

1.Technologies Used:
Python – Core programming language for data analysis.
Pandas – Data loading, cleaning, transformation, and manipulation.
NumPy – Numerical computations and array operations.
Matplotlib – Creating basic data visualizations.
Seaborn – Statistical data visualization and advanced plots.
Regular Expressions (Regex) – Extracting numeric values from text fields (e.g., "128 GB", "5000 mAh").
Jupyter Notebook – Interactive environment for performing and documenting the analysis.

2.Problem Statement:
The smartphone market offers thousands of mobile phones with different brands, specifications, prices, and customer ratings. Because of this large volume of data, it becomes difficult for customers and businesses to identify trends and make informed decisions.
The objective of this project is to perform Exploratory Data Analysis (EDA) on a Flipkart mobile phone dataset to understand customer preferences, analyze mobile specifications, identify top-performing brands, detect data quality issues, and extract meaningful business insights through statistical analysis and data visualization.

3.Project Objectives:
Understand the overall structure of the dataset.
Clean and preprocess the data.
Handle missing values and detect outliers.
Analyze customer ratings across different brands.
Compare mobile specifications such as RAM, Storage, Battery, and Display Size.
Identify top-performing smartphone brands.
Visualize relationships between different mobile specifications.
Generate business insights for decision-making.

4.Insights from the Analysis:
1. Customer Ratings
Most smartphones received user ratings between 4.0 and 4.5, indicating high customer satisfaction.
Only a small number of devices had ratings below 4.0.
2. Brand Performance
A few smartphone brands dominate the dataset with a large number of available models.
Brands with higher average ratings demonstrate better customer satisfaction and product quality.
3. RAM Analysis
Smartphones with 6 GB to 12 GB RAM generally received better user ratings.
Higher RAM improves performance but is not the only factor affecting customer satisfaction.
4. Storage Analysis
128 GB is the most common storage configuration.
Premium smartphones frequently offer 256 GB or higher storage capacities.
5. Battery Analysis
Most smartphones have batteries around 5000 mAh.
Devices with larger batteries are generally preferred for longer usage.
6. Display Size Analysis
Most smartphones feature display sizes between 6.5 and 6.7 inches, reflecting current market trends.
7. Correlation Analysis
RAM and Storage show a positive correlation.
Battery Capacity and Display Size have a moderate positive relationship.
User Rating has only a weak correlation with hardware specifications, suggesting that software experience and brand reputation also influence customer satisfaction.
8. Outlier Detection
Premium smartphones appear as outliers in features such as Selling Price, RAM, Storage, and Battery Capacity.
These outliers represent genuine high-end devices rather than data quality issues.
9. Data Quality
Missing values were successfully handled using appropriate imputation techniques.
Data types were standardized, making the dataset suitable for statistical analysis and visualization.
10. Business Insights
Customer satisfaction depends on multiple factors rather than hardware specifications alone.
Brand reputation, software optimization, and overall user experience play a significant role in smartphone ratings.
EDA provides valuable insights that can support product recommendations, market analysis, and business decision-making.
