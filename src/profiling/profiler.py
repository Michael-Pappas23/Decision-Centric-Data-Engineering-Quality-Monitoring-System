def profile_dataframe(df, name):

    rows, columns = df.shape

    print(f"\n========== {name} ==========")
    print(f"Rows: {rows}")
    print(f"Columns: {columns}")
    print("\nColumn Names:")
    for column in df.columns:
        print(column)
    
    print("\nData Types:")
    print(df.dtypes)