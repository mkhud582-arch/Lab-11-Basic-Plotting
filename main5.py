# Task 1: Load and Prepare the Data 

import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np 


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



# Task 2: Create Pivot Tables and Visualizations 


def create_pivot_table_visualizations(df):


    """Question 1"""

    # Create a Pivot Table to Calculate the Total Sales for Each Country
    calculate_total_sales = pd.pivot_table(
        df,
        index= "Country",
        values = "Sales",
        aggfunc= "sum"
)
    print("\nTotal Sales for Each Country:\n")
    print(round(calculate_total_sales, 2))

   # Plot the Countries with the Total Sales
    fig1, ax1 = plt.subplots()

    calculate_total_sales.plot(
        kind="barh",
        legend=False,
        ax=ax1
    )

    ax1.set_title("Total Sales by Country")
    ax1.set_xlabel("Total Sales")
    ax1.set_ylabel("Country")

    ax1.tick_params(axis="x", rotation=45)
    fig1.tight_layout()

    plt.show()

    
    """Question 2"""

    # Create a Month Column using InvoiceDate
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # Extract the Month to Determine the Datetime Values
    df["Month"] = df["InvoiceDate"].dt.to_period('M')

    # Filter the Countries
    countries = ["Netherlands", "EIRE", "Germany"]

    monthly_sales_filtered = df[
        df["Country"].isin(countries)
    ]

    # Create a Pivot Table to Calculate Monthly Sales for the Netherlands, EIRE, and Germany
    calculate_monthly_sales = pd.pivot_table(
        monthly_sales_filtered, 
        index = "Month",
        columns = "Country",
        values = "Sales",
        aggfunc = "sum"
    )  

    print("\nPivot Table Verification:\n")
    print(calculate_monthly_sales)

    # Plot the Monthly Sales for the Netherlands, EIRE, and Germany
    fig2, ax2 = plt.subplots()

    calculate_monthly_sales.plot(
        kind="line",
        legend=True,
        ax=ax2
    )

    ax2.set_title("Monthly Sales for the Netherlands, EIRE, and Germany")
    ax2.set_xlabel("Month")
    ax2.set_ylabel("Total Sales")

    ax2.tick_params(axis="x", rotation=0)
    fig2.tight_layout()

    plt.show()

    """Question 3"""

    # Examine the Descriptive Statistics of the Sales Column 
    descriptive_sales_statistics = df["Sales"].describe()
    print("\nSales Column Descriptive Statistics:\n")
    print(descriptive_sales_statistics)

    # Calculate the Number of Negative Sales Observations 
    negative_sales_obs = df[df["Sales"] < 0].shape[0]
    print("\nNumber of Negative Sales Observations:\n")
    print(negative_sales_obs)

    # Plot the Distribution of the Individual Sale Amounts
    sales_bins = [
        -np.inf,
        -1000,
        -100,
        -10,
        0,
        10,
        20,
        30,
        40,
        50,
        75,
        100,
        150,
        200,
        500,
        1000,
        np.inf
    ]  

    # Divide Numerical Sales Amounts into Intervals
    df["Sales_Interval"] = pd.cut(
        df["Sales"], 
        bins = sales_bins, 
        include_lowest = True
    )

    # Add a Check to Confirm that Every Observation was Assigned to an Interval 
    print("\nUnassigned Sales Observations:")
    print(df["Sales_Interval"].isna().sum())

    # Create a Pivot Table to Count the Distribution of Individual Sale Amounts
    sales_distribution = pd.pivot_table(
        df, 
        index = "Sales_Interval",
        values = "Sales", 
        aggfunc = "count", 
        observed = False
    )

    # Verify Pivot Table Counts
    print("\nTotal Observations in Pivot Table:")
    print(sales_distribution["Sales"].sum())

    print("\nTotal Observations in Dataset:")
    print(len(df))

    # Inspect the Pivot Table Output
    print("\nSales Distribution Pivot Table:\n")
    print(sales_distribution)

    # Graph the Distribution of the Individual Sale Amounts
    fig3, ax3 = plt.subplots(figsize=(14, 6))

    sales_distribution.plot(
        kind="bar",
        legend=False,
        ax=ax3
    )

    ax3.set_title("Distribution of Individual Sales Amounts")
    ax3.set_xlabel("Sales Amount Intervals")
    ax3.set_ylabel("Frequency")

    ax3.tick_params(axis="x", rotation=45)
    fig3.tight_layout()

    plt.show()

    return {
        "country_sales": calculate_total_sales,
        "monthly_sales": calculate_monthly_sales,
        "sales_distribution": sales_distribution,
        "figures": {
            "country_sales": fig1,
            "monthly_sales": fig2,
            "sales_distribution": fig3
        }
    }
