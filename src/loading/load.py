from src.utils.logger import logger
import os

from pyspark.sql.functions import col
from pyspark.sql.types import DateType, TimestampType


def write_csv(df, output_path):

    try:

        logger.info(f"Writing data to {output_path}")

        # Create directory if not exists
        os.makedirs(output_path, exist_ok=True)

        # Convert date/timestamp columns to string
        for field in df.schema.fields:

            if isinstance(field.dataType, (DateType, TimestampType)):

                df = df.withColumn(
                    field.name,
                    col(field.name).cast("string")
                )

        # Convert Spark DF → Pandas DF
        pandas_df = df.toPandas()

        # Write CSV
        pandas_df.to_csv(
            f"{output_path}/data.csv",
            index=False
        )

        logger.info(
            f"Successfully written data to {output_path}"
        )

    except Exception as e:

        logger.error(f"Error writing CSV: {e}")

        raise