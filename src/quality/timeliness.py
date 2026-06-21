import pandas as pd


def calculate_timeliness(sales_df):

    sales_df["Date"] = pd.to_datetime(
        sales_df["Date"]
    )

    latest_date = sales_df["Date"].max()

    print(latest_date)

    sales_df["Age_Days"]=(
        latest_date - sales_df["Date"]
    ).dt.days

    print(
        sales_df[
            ["Date", "Age_Days"]
        ]
    )

    stale_records = (
        sales_df["Age_Days"]> 30
    ).sum()

    print(
        f"Stale records: {stale_records}"
    )
    total_records = 15

    timeliness_score = (
        (total_records - stale_records)
        / total_records
    ) * 100

    print("Timeliness_Score:" , timeliness_score)
    
    return timeliness_score