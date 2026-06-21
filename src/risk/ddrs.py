def calculate_ddrs(
    completeness_score,
    accuracy_score,
    consistency_score,
    timeliness_score
):

    weighted_quality = (
        completeness_score * 0.15 +
        accuracy_score * 0.30 +
        consistency_score * 0.35 +
        timeliness_score * 0.20
    )

    ddrs = 100 - weighted_quality

    print("\n--- DDRS Report ---")
    print(f"Weighted Quality Score: {round(weighted_quality,2)}")
    print(f"Decision Risk Score: {round(ddrs,2)}")

    return ddrs