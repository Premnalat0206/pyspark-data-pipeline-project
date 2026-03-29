def read_customers(spark):
    df = spark.read.csv(
        "data/raw/customers.csv",
        header=True,
        inferSchema=True
    )

    return df