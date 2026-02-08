from src.loader import load_data
from src.cleaner import clean_data
from src.validator import validate_data
from src.metrics import calculate_metrics
from src.visuals import generate_visuals

DATA_PATH = "data/dirty_cafe_sales.csv"

def main():
    df = load_data(DATA_PATH)

    # 🔥 CLEAN FIRST
    clean_df = clean_data(df)
    clean_df.to_csv("data/cafe_sales_cleaned.csv", index=False)
    print("✅ Cleaned CSV exported")

    # 🔥 THEN VALIDATE
    issues = validate_data(clean_df)
    print("Validation issues:", issues)

    metrics = calculate_metrics(clean_df)
    generate_visuals(metrics)

    print("🚀 Pipeline executed successfully")

if __name__ == "__main__":
    main()