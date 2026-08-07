import sys
from pyspark.sql import SparkSession

def main():
    # 1. Parse Arguments
    if len(sys.argv) < 2:
        print("Usage: python explore.py <path_to_csv>")
        sys.exit(1)

    file_path = sys.argv[1]

    # 2. Initialize SparkSession
    spark = (SparkSession.builder
        .appName("Data Exploration")
        .getOrCreate())

    # 3. Load Dataset
    print(f"\n--- Loading Dataset: {file_path} ---")
    df = spark.read.csv(file_path, header=True, inferSchema=True)
    
    # 4. Display Schema
    print("\n--- Schema ---")
    df.printSchema()

    # # 5. Display Summary Statistics
    # print("\n--- Summary Statistics (like pandas.describe) ---")
    # # Using describe() to match pandas describe behavior (count, mean, stddev, min, max)
    # # df.summary() also includes quartiles (25%, 50%, 75%) which is even more like pandas.
    # df.summary().show(truncate=False)

if __name__ == "__main__":
    main()
