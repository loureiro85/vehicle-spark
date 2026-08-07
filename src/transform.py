import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, log1p, expr

# Constants for Paths
DYNAMIC_DATA_PATH = "data/raw/VED/Data/Extracted/*.csv"
STATIC_ICE_HEV_PATH = "data/raw/VED/Data/VED_Static_Data_ICE_HEV.csv"
STATIC_PHEV_EV_PATH = "data/raw/VED/Data/VED_Static_Data_PHEV_EV.csv"

# Constants for Column Renaming Mappings
RENAME_MAPPING_DYNAMIC = {
    "DayNum": "day_num",
    "VehId": "veh_id",
    "Trip": "trip",
    "Timestamp(ms)": "timestamp_ms",
    "Latitude[deg]": "latitude_deg",
    "Longitude[deg]": "longitude_deg",
    "Vehicle Speed[km/h]": "vehicle_speed_km_per_h",
    "MAF[g/sec]": "maf_g_per_sec",
    "Engine RPM[RPM]": "engine_rpm",
    "Absolute Load[%]": "absolute_load_pct",
    "OAT[DegC]": "oat_degc",
    "Short Term Fuel Trim Bank 1[%]": "short_term_fuel_trim_bank_1_pct",
    "Short Term Fuel Trim Bank 2[%]": "short_term_fuel_trim_bank_2_pct",
    "Long Term Fuel Trim Bank 1[%]": "long_term_fuel_trim_bank_1_pct",
    "Long Term Fuel Trim Bank 2[%]": "long_term_fuel_trim_bank_2_pct",
}

RENAME_MAPPING_ICE_HEV = {
    "Vehicle Type": "engine_type",
    "VehId": "veh_id",
    "Generalized_Weight": "generalized_weight"
}

RENAME_MAPPING_PHEV_EV = {
    "VehId": "veh_id",
    "EngineType": "engine_type",
    "Generalized_Weight": "generalized_weight"
}

EXPECTED_COLUMNS = [
    "veh_id", "trip", "timestamp_ms", "latitude_deg", "longitude_deg",
    "vehicle_speed_km_per_h", "maf_g_per_sec", "engine_rpm",
    "absolute_load_pct", "oat_degc", "short_term_fuel_trim_bank_1_pct",
    "short_term_fuel_trim_bank_2_pct", "long_term_fuel_trim_bank_1_pct",
    "long_term_fuel_trim_bank_2_pct", "datetime", "log_maf"
]

def add_datetime_column(df, day_num_col="day_num", out_col="datetime", baseline="2017-11-01 00:00:00"):
    """Helper function to calculate absolute datetime from fractional days since a baseline."""
    return df.withColumn(
        out_col,
        expr(f"timestamp('{baseline}') + interval 1 second * ({day_num_col} * 86400)")
    )

def main():
    # 1. Initialize SparkSession
    spark = (SparkSession.builder
        .appName("VED Data Transformation")
        .config("spark.sql.legacy.timeParserPolicy", "LEGACY")
        .getOrCreate())

    print("Spark Session Initialized.")
    
    # 2. Load Static Data
    # ICE/HEV
    df_static_ice = spark.read.csv(STATIC_ICE_HEV_PATH, header=True, inferSchema=True)
    df_static_ice = df_static_ice.withColumnsRenamed(RENAME_MAPPING_ICE_HEV)
    df_static_ice = df_static_ice.select("veh_id", "engine_type", "generalized_weight")
    
    # PHEV/EV
    df_static_ev = spark.read.csv(STATIC_PHEV_EV_PATH, header=True, inferSchema=True)
    df_static_ev = df_static_ev.withColumnsRenamed(RENAME_MAPPING_PHEV_EV)
    df_static_ev = df_static_ev.select("veh_id", "engine_type", "generalized_weight")
    
    # Combine static
    df_static = df_static_ice.union(df_static_ev)

    print("Static Data Loaded.")

    # 3. Load Dynamic Data
    # For testing, we might want to restrict to one file, but this takes the glob.
    df_dynamic = spark.read.csv(DYNAMIC_DATA_PATH, header=True, inferSchema=True)
    
    # 4. Apply Column Renaming to snake_case
    df_dynamic = df_dynamic.withColumnsRenamed(RENAME_MAPPING_DYNAMIC)

    # 5. Feature Engineering
    # Calculate log_maf = ln(MAF + 1)
    if "maf_g_per_sec" in df_dynamic.columns:
        df_dynamic = df_dynamic.withColumn("log_maf", log1p(col("maf_g_per_sec")))
    else:
        df_dynamic = df_dynamic.withColumn("log_maf", expr("NULL"))

    # Calculate Datetime from day_num (Days since Nov 1 2017)
    df_dynamic = add_datetime_column(df_dynamic)
    
    # Filter available columns just in case some are missing in raw data
    available_cols = [c for c in EXPECTED_COLUMNS if c in df_dynamic.columns]
    df_dynamic = df_dynamic.select(*available_cols)

    # 6. Join with Static Data
    df_main = df_dynamic.join(df_static, on="veh_id", how="inner")

    # 7. Segregation
    df_combustion = df_main.filter(col("engine_type") == "ICE")
    df_electric = df_main.filter(col("engine_type").isin("EV", "HEV", "PHEV"))

    # 8. Output to CSV
    os.makedirs("data/proc/Combustion", exist_ok=True)
    os.makedirs("data/proc/Electric", exist_ok=True)
    
    print("Writing Combustion Main...")
    df_combustion.write.mode("overwrite").option("header", "true").csv("data/proc/Combustion")
    
    print("Writing Electric Main...")
    df_electric.write.mode("overwrite").option("header", "true").csv("data/proc/Electric")

    print("Transformation completed successfully!")

if __name__ == "__main__":
    main()
