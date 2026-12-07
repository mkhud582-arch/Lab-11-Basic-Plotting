# Task 1: 
'''Task 1: Load and Prepare the Data
1.	Load the dataset using pd.read_csv().
2.	Explore the dataset using .head(), .info(), and .describe().
3.	Check for missing values using .isna().
4.	Create a Sales column by multiplying Quantity by UnitPrice.
'''
import pandas as pd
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
