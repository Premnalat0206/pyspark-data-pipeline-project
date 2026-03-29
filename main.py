from utils.spark_session import get_spark_session
from jobs.extract_csv import read_customers
from jobs.extract_api import fetch_api_data
from jobs.transform import transform_data
from jobs.load import load_data

def main():
    spark = get_spark_session()

    customers_df = read_customers(spark)
    orders_df = fetch_api_data(spark)

    final_df = transform_data(customers_df, orders_df)

    # Show result
    final_df.show()

    # Save data
    load_data(final_df)

    spark.stop()

if __name__ == "__main__":
    main()