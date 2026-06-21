import sqlite3
from pathlib import Path


def load_to_database(
    inventory_df,
    sales_df,
    suppliers_df,
    decision_df
):

    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    DB_PATH = PROJECT_ROOT / "database" / "inventory.db"

    conn = sqlite3.connect(DB_PATH)

    inventory_df.to_sql(
        "inventory",
        conn,
        if_exists="replace",
        index=False
    )

    sales_df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    suppliers_df.to_sql(
        "suppliers",
        conn,
        if_exists="replace",
        index=False
    )

    decision_df.to_sql(
        "decision_results",
        conn,
        if_exists="replace",
        index=False
    )

    conn.commit()
    conn.close()

    print("\nData loaded successfully.")