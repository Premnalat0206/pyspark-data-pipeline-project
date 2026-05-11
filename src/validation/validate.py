from pyspark.sql.functions import col


def validate_orders(df):

    # Remove null customer IDs
    df = df.filter(col("customer_id").isNotNull())

    # Remove invalid quantity
    df = df.filter(col("quantity") > 0)

    # Remove negative prices
    df = df.filter(col("price") > 0)

    # Remove duplicates
    df = df.dropDuplicates()

    return df