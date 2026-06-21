def calculate_dcs(
    completeness_score,
    accuracy_score,
    consistency_score,
    timeliness_score
):

    dcs = (
        completeness_score +
        accuracy_score +
        consistency_score +
        timeliness_score
    ) / 4

    print("\n--- Decision Confidence Score ---")
    print(f"Confidence Score: {round(dcs,2)}")

    return dcs