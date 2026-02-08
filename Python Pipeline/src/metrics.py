def calculate_metrics(df):
    metrics = {}

    # Revenue by item
    metrics["revenue_by_item"] = (
        df.groupby("item")["total_spent"]
        .sum()
        .sort_values(ascending=False)
    )

    # Revenue by location
    metrics["revenue_by_location"] = (
        df.groupby("location")["total_spent"]
        .sum()
        .sort_values(ascending=False)
    )

    # Daily sales trend
    metrics["daily_sales"] = (
        df.groupby(df["transaction_date"].dt.date)["total_spent"]
        .sum()
    )

    return metrics