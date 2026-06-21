from pathlib import Path
from datetime import datetime
import pandas as pd


def update_ddrs_history(ddrs_score):

    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    history_path = (
        PROJECT_ROOT
        / "outputs"
        / "ddrs_history.csv"
    )

    new_record = pd.DataFrame({

        "Run_Date": [
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        ],

        "DDRS": [
            round(ddrs_score, 2)
        ]
    })

    if history_path.exists():

        history_df = pd.read_csv(
            history_path
        )

        history_df = pd.concat(
            [history_df, new_record],
            ignore_index=True
        )

    else:

        history_df = new_record

    history_df.to_csv(
        history_path,
        index=False
    )

    print(
        f"\nDDRS History Updated:"
        f"\n{history_path}"
    )

    return history_df