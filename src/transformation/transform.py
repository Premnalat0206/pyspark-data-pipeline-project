from pyspark.sql.functions import (
    col,
    sum,
    count
)


def transform_orders(
    orders_df,
    customers_df,
    products_df
):

    # Create total amount

    orders_df = orders_df.withColumn(
        "total_amount",
        col("quantity") * col("price")
    )

    # Join customers

    orders_customers_df = orders_df.join(
        customers_df,
        on="customer_id",
        how="inner"
    )

    # Join products

    final_df = orders_customers_df.join(
        products_df,
        on="product_id",
        how="inner"
    )
    
    final_df = final_df.repartition(4)
    return final_df


def generate_daily_sales(df):

    return df.groupBy("order_date").agg(
        sum("total_amount").alias("daily_revenue")
    )


def generate_city_sales(df):

    return df.groupBy("city").agg(
        sum("total_amount").alias("city_revenue")
    )


def generate_top_customers(df):

    return df.groupBy(
        "customer_id",
        "customer_name"
    ).agg(
        sum("total_amount").alias("total_spent"),
        count("order_id").alias("total_orders")
    )