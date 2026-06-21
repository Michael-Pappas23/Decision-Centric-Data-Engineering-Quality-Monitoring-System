def calculate_accuracy(df, column_name):
    total_values = df[column_name].count()
    invalid_values = (df[column_name] < 0).sum()
    valid_values = total_values - invalid_values
    accuracy_score = (
        valid_values / total_values
        ) * 100
    print("\n--- Accuracy Report ---")
    print(f"Known Values: {total_values}")
    print(f"Invalid Values: {invalid_values}")
    print(f"Accuracy Score: {round(accuracy_score,2)}%")
    
    return accuracy_score