import os
import tempfile
import matplotlib.pyplot as plt

def generate_visuals(metrics):
    output_dir = os.path.join(tempfile.gettempdir(), "cafe_project_outputs")
    os.makedirs(output_dir, exist_ok=True)

    # Top items
    metrics["revenue_by_item"].head(10).plot(kind="bar", title="Top 10 Items by Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "revenue_by_item.png"))
    plt.close()

    # Revenue by location
    metrics["revenue_by_location"].plot(kind="bar", title="Revenue by Location")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "revenue_by_location.png"))
    plt.close()

    # Daily sales trend
    metrics["daily_sales"].plot(kind="line", title="Daily Sales Trend")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "daily_sales_trend.png"))
    plt.close()

    print("✅ Visuals generated at:", output_dir)