import pandas as pd

def clean_data(df):
    # 🔥 STEP 1: STANDARDIZE COLUMN NAMES FIRST
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # 🔥 STEP 2: DROP ROWS WITH MISSING CORE VALUES
    df = df.dropna(subset=[
        "item",
        "quantity",
        "price_per_unit",
        "total_spent"
    ])

    # 🔥 STEP 3: TYPE CONVERSIONS
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price_per_unit"] = pd.to_numeric(df["price_per_unit"], errors="coerce")
    df["total_spent"] = pd.to_numeric(df["total_spent"], errors="coerce")

    # 🔥 STEP 4: REMOVE INVALID VALUES
    df = df[
        (df["quantity"] > 0) &
        (df["price_per_unit"] > 0) &
        (df["total_spent"] > 0)
    ]

    # 🔥 STEP 5: DATE PARSING
    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"],
        errors="coerce"
    )

    # 🔥 STEP 6: FILL CATEGORICAL NULLS
    df["payment_method"] = df["payment_method"].fillna("Unknown")
    df["location"] = df["location"].fillna("Unknown")

    return df