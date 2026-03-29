from pyspark.sql.functions import col, count

def transform_data(customers_df, orders_df):

    # Clean customers
    customers_df = customers_df.dropna(subset=["name"])
    customers_df = customers_df.dropDuplicates(["customer_id"])

    # Rename for join
    orders_df = orders_df.withColumnRenamed("userId", "customer_id")

    # Join
    joined_df = customers_df.join(orders_df, on="customer_id", how="inner")

    # 🔥 AGGREGATION (IMPORTANT)
    agg_df = joined_df.groupBy("customer_id", "name").agg(
        count("id").alias("total_orders")
    )

    return agg_df