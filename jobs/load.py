def load_data(df):
    try:
        # Primary (industry standard)
        df.coalesce(1).write.mode("overwrite").parquet("data/processed/final_output_parquet")
    except Exception as e:
        print("Parquet write failed, switching to CSV...")

        # Fallback for local Windows
        df.coalesce(1).write.mode("overwrite").csv("data/processed/final_output_csv", header=True)