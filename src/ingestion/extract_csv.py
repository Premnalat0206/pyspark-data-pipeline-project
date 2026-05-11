from pyspark.sql import DataFrame


def read_csv_data(spark, path) -> DataFrame:

    df = spark.read.csv(
        path,
        header=True,
        inferSchema=True
    )

    return df