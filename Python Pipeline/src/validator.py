def validate_data(df):
    issues = {}

    # Missing values
    issues["missing_values"] = df.isna().sum().to_dict()

    # Safe checks (only if columns exist)
    if "quantity" in df.columns:
        issues["invalid_quantity"] = (df["quantity"] <= 0).sum()
    else:
        issues["invalid_quantity"] = "Column not found"

    if "price_per_unit" in df.columns:
        issues["invalid_price"] = (df["price_per_unit"] <= 0).sum()
    else:
        issues["invalid_price"] = "Column not found"

    if "total_spent" in df.columns:
        issues["invalid_total"] = (df["total_spent"] <= 0).sum()
    else:
        issues["invalid_total"] = "Column not found"

    return issues