from pathlib import Path
import pandas as pd


def save_decision_report(decision_df):

    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    output_path = (
        PROJECT_ROOT
        / "outputs"
        / "decision_report.csv"
    )

    decision_df.to_csv(
        output_path,
        index=False
    )

    print(
        f"\nDecision report saved:"
        f"\n{output_path}"
    )


def save_executive_report(
    completeness_score,
    accuracy_score,
    consistency_score,
    timeliness_score,
    ddrs_score
):

    executive_df = pd.DataFrame({

        "Metric": [
            "Completeness",
            "Accuracy",
            "Consistency",
            "Timeliness",
            "DDRS"
        ],

        "Score": [
            round(completeness_score, 2),
            round(accuracy_score, 2),
            round(consistency_score, 2),
            round(timeliness_score, 2),
            round(ddrs_score, 2)
        ]
    })

    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    output_path = (
        PROJECT_ROOT
        / "outputs"
        / "executive_report.csv"
    )

    executive_df.to_csv(
        output_path,
        index=False
    )

    print(
        f"\nExecutive report saved:"
        f"\n{output_path}"
    )

def save_ddrs_report(ddrs_score):

    ddrs_df = pd.DataFrame({
        "DDRS_Score": [round(ddrs_score, 2)]
    })

    project_root = Path(__file__).resolve().parents[2]

    output_path = (
        project_root
        / "outputs"
        / "ddrs_report.csv"
    )

    ddrs_df.to_csv(
        output_path,
        index=False
    )

    print(
        f"\nDDRS report saved:"
        f"\n{output_path}"
    )