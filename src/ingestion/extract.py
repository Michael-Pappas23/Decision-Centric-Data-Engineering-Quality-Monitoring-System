from pathlib import Path
import pandas as pd
from src.profiling.profiler import profile_dataframe
from src.quality.completeness import calculate_completeness
from src.quality.accuracy import calculate_accuracy
from src.quality.consistency import calculate_consistency
from src.quality.timeliness import calculate_timeliness
from src.risk.ddrs import calculate_ddrs
from src.decision.inventory_engine import smart_reorder_engine
from src.ingestion.transform import (
    calculate_sales_velocity,
    calculate_days_of_inventory
)
from src.ingestion.load import load_to_database
from src.reporting.dashboard import (
    save_decision_report,
    save_executive_report,
    save_ddrs_report
)
from src.risk.dcs import calculate_dcs
from src.reporting.ddrs_history import update_ddrs_history
from src.reporting.pdf_report import generate_pdf_report

def extract_data():
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    inventory_path = PROJECT_ROOT / "data" / "raw" / "inventory.csv"
    sales_path = PROJECT_ROOT / "data" / "raw" / "sales.csv"
    suppliers_path = PROJECT_ROOT / "data" / "raw" / "suppliers.csv"

    inventory_df = pd.read_csv(inventory_path)
    sales_df = pd.read_csv(sales_path)
    suppliers_df = pd.read_csv(suppliers_path)

    # ----------------------------
    # Profiling
    # ----------------------------

    profile_dataframe(inventory_df, "INVENTORY")
    profile_dataframe(sales_df, "SALES")
    profile_dataframe(suppliers_df, "SUPPLIERS")

    # ----------------------------
    # Data Quality Metrics
    # ----------------------------

    completeness_score = calculate_completeness(
        inventory_df
    )

    accuracy_score = calculate_accuracy(
        inventory_df,
        "Stock_Level"
    )

    consistency_score = calculate_consistency(
        inventory_df,
        sales_df,
        suppliers_df
    )

    timeliness_score = calculate_timeliness(
        sales_df
    )

    # ----------------------------
    # DDRS
    # ----------------------------

    ddrs_score = calculate_ddrs(
        completeness_score,
        accuracy_score,
        consistency_score,
        timeliness_score
    )

    print(f"\nFinal DDRS Score: {round(ddrs_score, 2)}")
    
    update_ddrs_history(
    ddrs_score
    )

    dcs_score = calculate_dcs(
    completeness_score,
    accuracy_score,
    consistency_score,
    timeliness_score
    )

    print(f"\n DCS Score: {round(dcs_score, 2)}")

    generate_pdf_report(
        completeness_score,
        accuracy_score,
        completeness_score,
        timeliness_score,
        ddrs_score,
        dcs_score
    )

    save_executive_report(
        completeness_score,
        accuracy_score,
        consistency_score,
        timeliness_score,
        ddrs_score
    )

    save_ddrs_report(
        ddrs_score
    )

    sales_velocity_df = calculate_sales_velocity(
        sales_df
    )

    doi_df = calculate_days_of_inventory(
        inventory_df,
        sales_velocity_df
    )

    decision_df = smart_reorder_engine(
    doi_df,
    suppliers_df
    )

    save_decision_report(
        decision_df
    )

    load_to_database(
        inventory_df,
        sales_df,
        suppliers_df,
        decision_df
    )

    return (
        inventory_df,
        sales_df,
        suppliers_df
    )


if __name__ == "__main__":
    extract_data()