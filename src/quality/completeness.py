def calculate_completeness(df):

    rows, columns = df.shape

    total_values = rows * columns

    missing_values = df.isnull().sum().sum()

    completeness_score = (
        (total_values - missing_values)
        / total_values
    ) * 100

    print("\n--- Completeness Report ---")
    print(f"Total Values: {total_values}")
    print(f"Missing Values: {missing_values}")
    print(f"Completeness Score: {round(completeness_score,2)}%")
    
    return completeness_score