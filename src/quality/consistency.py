def calculate_consistency(inventory_df, sales_df, suppliers_df):
    duplicates = inventory_df["Product_ID"].duplicated().sum()
    inventory_products = set(
    inventory_df["Product_ID"]
    )
    sales_products = set(
    sales_df["Product_ID"]
    )
    
    missing_products = (
    sales_products - inventory_products
    )
    
    
    print("\n--- Consistency Report ---")
    print(f"Duplicate Product IDs: {duplicates}")
    print(missing_products)

    total_issues = (
        duplicates +
        len(missing_products)
        )
    
    total_products = len(
        inventory_products.union(
            sales_products
        )
    )
    
    consistency_score = (
       (total_products - total_issues)
       /total_products
    )* 100

    print(
        f"Consistency Score: "
        f"{round(consistency_score,2)}%"
        )
    
    return consistency_score