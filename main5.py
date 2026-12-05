# Task 1: Load and Prepare the Data 

import pandas as pd 
import matplotlib.pyplot as plt 


def load_prepare_data():

    # (1) Load the dataset using pd.read_csv

    df = pd.read_csv(
        "Data/Online_Retail.csv", 
        encoding= "cp1252"
    )

    # (2) Explore the Dataset using .head(), .info(), and .describe()

    # Extract the first five rows 
    df_rows = df.head()
    print("\nFirst Five Online Retail Rows:\n")
    print(df_rows)

    # Determine the dataset structure and schema using .info()
    print("\nOnline Retail Dataset Structure and Schema Information:\n")
    df.info()

    # Obtain summary descriptive statistics of the DataFrame using .describe()
    df_describe = df.describe()
    print("\nOnline Retail Dataset Statistical Summary:\n")
    print(round(df_describe, 2))


    # (3) Check for Missing Values using .isna()

    # Check Total Missing Values
    df_missing_values = df.isna().sum()
    print("\nOnline Retail Dataset Missing Values:\n")
    print(df_missing_values)


    # (4) Create Sales Column by Multiplying Quantity by UnitPrice

    # Create Sales Column
    df["Sales"] = df["Quantity"] * df["UnitPrice"]
    print("\nSales Column:\n")
    print(df[["Quantity", "UnitPrice", "Sales"]].head())
    
    return df 

df = load_prepare_data()

# Task 2: Create Pivot Tables and Visualizations 

# def create_pivot_table_visualizations(df):



# create_pivot_table_visualizations()