# Task 1: 
'''Task 1: Load and Prepare the Data
1.	Load the dataset using pd.read_csv().
2.	Explore the dataset using .head(), .info(), and .describe().
3.	Check for missing values using .isna().
4.	Create a Sales column by multiplying Quantity by UnitPrice.
'''
import pandas as pd

import matplotlib.pyplot as plt

def loading_data():
    df = pd.read_csv('Online Retail.csv')

    print(df.head())
    print(df.info())
    print(df.describe())
    print(df.isna().sum())
    df['Sales'] = df['Quantity'] * df['UnitPrice']
    print(df.head())
    return df

df = loading_data()


#task 2 questions 2,3

'''Task 2: Analyze Sales and Create Visualizations
Use Pandas operations to summarize the sales data and Matplotlib to
 create the following three visualizations.'''
'''. Monthly Sales Over Time
•	Calculate monthly sales for the Netherlands, EIRE, and Germany.
•	Create a plot comparing monthly sales over time for these countries.
3. Distribution of Individual Sales Amounts
•	Examine the distribution of individual sales amounts.
•	Create a plot showing how individual sales amounts are distributed.
'''
def analyze_sales(df):
    # Calculate monthly sales for the Netherlands, EIRE, and Germany
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['Month'] = df['InvoiceDate'].dt.to_period('M')
    monthly_sales = df.groupby(['Country', 'Month'])['Sales'].sum().reset_index()
    
    # Filter for the specified countries
    countries = ['Netherlands', 'EIRE', 'Germany']
    monthly_sales_filtered = monthly_sales[monthly_sales['Country'].isin(countries)]
    
    # Plotting Monthly Sales Over Time
    plt.figure(figsize=(12, 6))
    for country in countries:
        country_data = monthly_sales_filtered[monthly_sales_filtered['Country'] == country]
        plt.plot(country_data['Month'].astype(str), country_data['Sales'], label=country)
    
    plt.title('Monthly Sales Over Time')
    plt.xlabel('Month')
    plt.ylabel('Sales')
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    # Distribution of Individual Sales Amounts
    plt.figure(figsize=(10, 6))
    plt.hist(df['Sales'], bins=50, color='blue', alpha=0.7)
    plt.title('Distribution of Individual Sales Amounts')
    plt.xlabel('Sales Amount')
    plt.ylabel('Frequency')
    plt.xlim(0, 1000)  # Limit x-axis for better visualization
    plt.tight_layout()
    plt.show()

analyze_sales(df)
