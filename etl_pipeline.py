import pandas as pd
import pyodbc
import logging

logging.basicConfig(
    filename="etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def extract_data():
    df = pd.read_csv("orders.csv")
    print("Data extracted successfully!")
    logging.info("Data extracted successfully")
    return df

def transform_data(df):
    df = df.drop_duplicates()
    df = df.reset_index(drop=True)

    df["price"] = df["price"].fillna(
        df.groupby("product")["price"].transform("mean")
    )

    df["quantity"] = df["quantity"].fillna(
        df["quantity"].median()
    )

    df["category"] = df["category"].str.capitalize()

    df["price"] = df["price"].astype(int)
    df["quantity"] = df["quantity"].astype(int)

    df["order_date"] = pd.to_datetime(df["order_date"])

    df["total_amount"] = df["price"] * df["quantity"]

    print("Data transformed successfully!")
    logging.info("Data transformed successfully")

    return df
def validate_data(df):
    duplicate_ids = df["order_id"].duplicated().sum()
    missing_values = df.isnull().sum().sum()
    invalid_prices = (df["price"] <= 0).sum()
    invalid_quantities = (df["quantity"] <= 0).sum()

    print("\nData Validation Results:")
    print("Duplicate order IDs:", duplicate_ids)
    print("Missing values:", missing_values)
    print("Invalid prices:", invalid_prices)
    print("Invalid quantities:", invalid_quantities)

    if (
        duplicate_ids > 0
        or missing_values > 0
        or invalid_prices > 0
        or invalid_quantities > 0
    ):
        raise ValueError("Data validation failed!")

    print("Data validation passed!")
    logging.info("Data validation passed")

    return df

def load_data(df):
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=DataEngineering;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
        "Connection Timeout=5;"
    )

    cursor = conn.cursor()

    inserted = 0
    skipped = 0

    for index, row in df.iterrows():

        cursor.execute(
            "SELECT order_id FROM Orders WHERE order_id = ?",
            int(row["order_id"])
        )

        existing_order = cursor.fetchone()

        if existing_order:
            skipped += 1

        else:
            cursor.execute(
                """
                INSERT INTO Orders
                (order_id, customer, product, category,
                 price, quantity, order_date, total_amount)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                int(row["order_id"]),
                row["customer"],
                row["product"],
                row["category"],
                int(row["price"]),
                int(row["quantity"]),
                row["order_date"].date(),
                int(row["total_amount"])
            )

            inserted += 1

    conn.commit()

    cursor.close()
    conn.close()

    print("\nData loaded successfully!")
    print("New orders inserted:", inserted)
    print("Existing orders skipped:", skipped)
    logging.info(
    f"Data loaded successfully - Inserted: {inserted}, Skipped: {skipped}"
)

def main():
    try:
        print("\nETL Pipeline started...")
        logging.info("ETL Pipeline started")

        df = extract_data()
        df = transform_data(df)
        df = validate_data(df)
        load_data(df)

        print("\nETL Pipeline completed successfully!")
        logging.info("ETL Pipeline completed successfully")  

    except Exception as error:
        print("\nETL Pipeline failed!")
        print("Error:", error)
        logging.exception(f"ETL Pipeline failed: {error}")

main()

