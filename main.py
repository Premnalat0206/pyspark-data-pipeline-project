from pyspark.sql import SparkSession

# Config Imports
from config.config import (
    ORDERS_PATH,
    CUSTOMERS_PATH,
    PRODUCTS_PATH,
    CLEANED_OUTPUT_PATH,
    DAILY_SALES_OUTPUT_PATH,
    CITY_SALES_OUTPUT_PATH,
    TOP_CUSTOMERS_OUTPUT_PATH,
    APP_NAME
)

# Ingestion Imports
from src.ingestion.extract_csv import read_csv_data

# Validation Imports
from src.validation.validate import validate_orders

# Transformation Imports
from src.transformation.transform import (
    transform_orders,
    generate_daily_sales,
    generate_city_sales,
    generate_top_customers
)

# Loading Import
from src.loading.load import write_csv

# Logger Import
from src.utils.logger import logger


def main():

    spark = SparkSession.builder \
        .appName(APP_NAME) \
        .config(
            "spark.hadoop.fs.file.impl",
            "org.apache.hadoop.fs.LocalFileSystem"
        ) \
        .config(
            "spark.hadoop.fs.AbstractFileSystem.file.impl",
            "org.apache.hadoop.fs.local.LocalFs"
        ) \
        .getOrCreate()

    try:

        # -----------------------------
        # Pipeline Started
        # -----------------------------

        logger.info("Pipeline Started")
        print("Pipeline Started")

        # -----------------------------
        # Read Datasets
        # -----------------------------

        orders_df = read_csv_data(
            spark,
            ORDERS_PATH
        )

        customers_df = read_csv_data(
            spark,
            CUSTOMERS_PATH
        )

        products_df = read_csv_data(
            spark,
            PRODUCTS_PATH
        )

        logger.info("Datasets Loaded Successfully")
        print("Datasets Loaded Successfully")

        # -----------------------------
        # Validate Orders Data
        # -----------------------------

        validated_orders_df = validate_orders(
            orders_df
        )

        logger.info("Validation Completed")
        print("Validation Completed")

        # -----------------------------
        # Transform Data
        # -----------------------------

        transformed_df = transform_orders(
            validated_orders_df,
            customers_df,
            products_df
        )

        # Cache transformed dataframe
        transformed_df.cache()

        logger.info("Transformation Completed")
        print("Transformation Completed")

        # -----------------------------
        # Generate Analytics
        # -----------------------------

        daily_sales_df = generate_daily_sales(
            transformed_df
        )

        city_sales_df = generate_city_sales(
            transformed_df
        )

        top_customers_df = generate_top_customers(
            transformed_df
        )

        logger.info("Analytics Generated Successfully")
        print("Analytics Generated Successfully")

        # -----------------------------
        # Write Outputs
        # -----------------------------

        write_csv(
            transformed_df,
            CLEANED_OUTPUT_PATH
        )

        write_csv(
            daily_sales_df,
            DAILY_SALES_OUTPUT_PATH
        )

        write_csv(
            city_sales_df,
            CITY_SALES_OUTPUT_PATH
        )

        write_csv(
            top_customers_df,
            TOP_CUSTOMERS_OUTPUT_PATH
        )

        logger.info("Pipeline Completed Successfully")
        print("Pipeline Completed Successfully")

    except Exception as e:

        logger.error(f"Pipeline Failed: {e}")

        print(f"Pipeline Failed: {e}")

    finally:

        spark.stop()


if __name__ == "__main__":

    main()