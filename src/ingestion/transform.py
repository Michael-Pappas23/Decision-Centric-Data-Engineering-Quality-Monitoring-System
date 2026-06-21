import pandas as pd


def calculate_sales_velocity(sales_df):

    sales_velocity = (
        sales_df
        .groupby("Product_ID")["Units_Sold"]
        .mean()
        .reset_index()
    )

    sales_velocity.rename(
        columns={
            "Units_Sold": "Avg_Daily_Sales"
        },
        inplace=True
    )

    print("\n--- Sales Velocity ---")
    print(sales_velocity)

    return sales_velocity

def calculate_days_of_inventory(
    inventory_df,
    sales_velocity_df
):

    doi_df = inventory_df.merge(
        sales_velocity_df,
        on="Product_ID",
        how="left"
    )

    doi_df["Days_Of_Inventory"] = (
        doi_df["Stock_Level"] /
        doi_df["Avg_Daily_Sales"]
    )

    print("\n--- Days Of Inventory ---")
    print(
        doi_df[
            [
                "Product_ID",
                "Stock_Level",
                "Avg_Daily_Sales",
                "Days_Of_Inventory"
            ]
        ]
    )

    return doi_df