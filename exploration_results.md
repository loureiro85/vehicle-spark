# Data Exploration: Kaggle VED Electric Dataset

This table presents the summary statistics (similar to `pandas.describe()`) calculated using PySpark across **7,855,920 rows** in the `VED_Electric_Master_Cleaned.csv` dataset.

| Feature | count | mean | stddev | min | 25% | 50% | 75% | max |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **VehId** | 7,855,920 | 427.62 | 109.96 | 5 | 374 | 430 | 526 | 610 |
| **Trip** | 7,855,920 | 1414.02 | 792.22 | 2 | 861 | 1309 | 1845 | 4411 |
| **Timestampms** | 7,855,920 | 477,258.57 | 578,126.36 | 0 | 130,600 | 310,000 | 604,000 | 8,377,200 |
| **Latitude_deg** | 7,855,920 | 42.27 | 0.02 | 42.22 | 42.25 | 42.27 | 42.28 | 42.32 |
| **Longitude_deg** | 7,855,920 | -83.72 | 0.03 | -83.80 | -83.74 | -83.73 | -83.70 | -83.67 |
| **Vehicle_Speed_km_per_h** | 7,855,920 | 42.72 | 24.58 | 0.0 | 25.0 | 45.0 | 59.0 | 152.0 |
| **MAF_g_per_sec** | 7,855,920 | 6.95 | 8.71 | 0.0 | 0.64 | 2.57 | 11.67 | 158.56 |
| **Engine_RPM_RPM** | 7,855,920 | 881.99 | 867.28 | 0.0 | 0.0 | 1038.0 | 1478.0 | 5896.0 |
| **Absolute_Load_pct** | 7,855,920 | 28.56 | 101.50 | 0.0 | 7.84 | 28.64 | 46.27 | 22463.53 |
| **OAT_DegC** | 7,855,920 | 11.23 | 12.17 | -39.94 | 2.0 | 9.54 | 22.0 | 46.96 |
| **Generalized_Weight** | 7,855,920 | 3322.79 | 485.17 | 2500.0 | 3000.0 | 3000.0 | 3500.0 | 5000.0 |
| **log_MAF** | 7,855,920 | 1.46 | 1.12 | 0.0 | 0.49 | 1.27 | 2.53 | 5.07 |

**Observation:**
Engine RPM having a 25% percentile of `0.0` strongly highlights the Electric (EV/HEV) nature of this dataset, as the combustion engine is frequently completely shut off during driving!
