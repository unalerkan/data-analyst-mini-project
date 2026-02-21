from pathlib import Path
import os

import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text


def get_db_url() -> str:
    load_dotenv()
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME", "analytics_demo")
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "postgres")
    return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{name}"


def main() -> None:
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    engine = create_engine(get_db_url())

    monthly_query = text(
        """
        SELECT
            DATE_TRUNC('month', order_date)::date AS month,
            SUM(amount)::numeric(10,2) AS total_revenue,
            COUNT(*) AS total_orders
        FROM orders
        GROUP BY 1
        ORDER BY 1;
        """
    )

    top_customer_query = text(
        """
        SELECT
            c.full_name,
            c.city,
            SUM(o.amount)::numeric(10,2) AS total_spent
        FROM orders o
        JOIN customers c ON c.customer_id = o.customer_id
        GROUP BY 1, 2
        ORDER BY total_spent DESC
        LIMIT 3;
        """
    )

    with engine.connect() as conn:
        monthly_df = pd.read_sql(monthly_query, conn)
        top_customer_df = pd.read_sql(top_customer_query, conn)

    monthly_csv = reports_dir / "monthly_revenue.csv"
    top_customer_csv = reports_dir / "top_customers.csv"

    monthly_df.to_csv(monthly_csv, index=False)
    top_customer_df.to_csv(top_customer_csv, index=False)

    plt.figure(figsize=(8, 5))
    plt.bar(monthly_df["month"].astype(str), monthly_df["total_revenue"], color="#2a9d8f")
    plt.title("Monthly Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()

    chart_path = reports_dir / "monthly_revenue.png"
    plt.savefig(chart_path)
    plt.close()

    print("Analiz tamamlandi.")
    print(f"- CSV: {monthly_csv}")
    print(f"- CSV: {top_customer_csv}")
    print(f"- Grafik: {chart_path}")


if __name__ == "__main__":
    main()
