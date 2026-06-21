import pandas as pd

def smart_reorder_engine(
    doi_df,
    suppliers_df
):

    decision_df = doi_df.merge(
        suppliers_df,
        on="Product_ID",
        how="left"
    )

    print("\n--- Smart Reorder Engine ---")

    decisions = []
    for _, row in decision_df.iterrows():

        doi = row["Days_Of_Inventory"]
        lead_time = row["Lead_Time_Days"]

        if pd.isna(doi):
            decision = "REVIEW REQUIRED"

        elif doi < 0:
            decision = "INVALID DATA"

        elif doi < lead_time:
            decision = "REORDER NOW"

        else:
            decision = "SAFE"

        decisions.append(decision)

        print(
            f"{row['Product_ID']} | "
            f"DOI={round(doi,2) if pd.notna(doi) else 'NA'} | "
            f"LeadTime={lead_time} | "
            f"{decision}"
        )
    
    decision_df["Decision"] = decisions
    return decision_df