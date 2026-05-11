from pyspark.sql import SparkSession

def get_spark_session():
    spark = SparkSession.builder \
        .appName("Mini Data Pipeline") \
        .master("local[*]") \
        .config("spark.hadoop.io.native.lib.available", "false") \
        .config("spark.sql.parquet.output.committer.class", "org.apache.spark.internal.io.cloud.PathOutputCommitProtocol") \
        .config("spark.sql.sources.commitProtocolClass", "org.apache.spark.internal.io.cloud.PathOutputCommitProtocol") \
        .getOrCreate()

    return spark