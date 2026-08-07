# PySpark Challenge: Distributed Processing Engine

## 🎯 Goal
Transform data with PySpark locally and on the cloud.

## 📋 Acceptance Criteria
The transformed raw data (from Git) matches the expected output (from Kaggle).

## 🛠️ Setup

### 1. Software Installation
- [x] Docker (Runtime)
- [x] Helm (Kubernetes Package Manager)
- [x] Kubectl (Kubernetes CLI)
- [x] Kind (Kubernetes in Docker)

**References:**
- [Kind Documentation](https://kind.sigs.k8s.io/)
- [Kubectl Reference](https://kubernetes.io/docs/reference/kubectl/)
- [Helm Documentation](https://helm.sh/pt/)

### 2. Datasets
Download raw and processed datasets from Git and Kaggle:

#### Vehicle Energy Dataset (VED)
This is by far the most robust and real-world option, widely used in engineering research and automotive predictive modeling.

- **Origin**: It is a large-scale database containing fuel and energy consumption information collected from 383 personal cars (including gasoline, hybrid, and electric models) in Ann Arbor, Michigan.
- **The Data**: The information was extracted using OBD-II readers installed in the vehicles, covering approximately 374,000 miles of driving in both urban environments and highways.
- **Metrics**: The dataset captures GPS trajectories, engine speed (RPM), vehicle speed, and auxiliary energy use in a time-series format.
- **Where to Access**:
  - **Original Repository (GitHub)**: The official project repository contains the original files, including dynamic data (driving time series) and static data (detailed vehicle parameters). Access it here: [gsoh/VED](https://github.com/gsoh/VED).
  - **Structured Version (Kaggle)**: A structured and segmented version separating ICE and EV telemetry. Features ~18.2 million rows of real driving data. Direct link: [Vehicle Energy & Telemetry Dataset](https://www.kaggle.com/datasets/yashseth25/ved-segregated).

### 3. Data Overview

#### Source Data Schemas
The pipeline ingests data from three different raw sources with varying structures:

**1. Dynamic Driving Data (Telemetry)**
```text
root
 |-- DayNum: double
 |-- VehId: integer
 |-- Trip: integer
 |-- Timestamp(ms): integer
 |-- Latitude[deg]: double
 |-- Longitude[deg]: double
 |-- Vehicle Speed[km/h]: double
 |-- MAF[g/sec]: double
 |-- Engine RPM[RPM]: double
 |-- Absolute Load[%]: double
 |-- OAT[DegC]: double
 |-- Fuel Rate[L/hr]: double
 |-- Air Conditioning Power[kW]: double
 |-- Air Conditioning Power[Watts]: double
 |-- Heater Power[Watts]: double
 |-- HV Battery Current[A]: double
 |-- HV Battery SOC[%]: double
 |-- HV Battery Voltage[V]: double
 |-- Short Term Fuel Trim Bank 1[%]: double
 |-- Short Term Fuel Trim Bank 2[%]: double
 |-- Long Term Fuel Trim Bank 1[%]: double
 |-- Long Term Fuel Trim Bank 2[%]: double
```

**2. Static Data (Gas/Hybrid Cars)**
```text
root
 |-- VehId: integer
 |-- Vehicle Type: string
 |-- Vehicle Class: string
 |-- Engine Configuration & Displacement: string
 |-- Transmission: string
 |-- Drive Wheels: string
 |-- Generalized_Weight: string
```

**3. Static Data (Plug-in/Electric Cars)**
```text
root
 |-- VehId: integer
 |-- EngineType: string
 |-- Vehicle Class: string
 |-- Engine Configuration & Displacement: string
 |-- Transmission: string
 |-- Drive Wheels: string
 |-- Generalized_Weight: integer
```

#### Target Dataset Schema
Using PySpark to explore and combine these raw files, the processed tables feature a standardized schema combining both dynamic driving time-series and static vehicle specifications.

**Master Output Schema:**
```text
root
 |-- VehId: integer
 |-- Trip: integer
 |-- Timestampms: integer
 |-- Latitude_deg: double
 |-- Longitude_deg: double
 |-- Vehicle_Speed_km_per_h: double
 |-- MAF_g_per_sec: double
 |-- Engine_RPM_RPM: double
 |-- Absolute_Load_pct: double
 |-- OAT_DegC: double
 |-- Short_Term_Fuel_Trim_Bank_1_pct: double
 |-- Short_Term_Fuel_Trim_Bank_2_pct: double
 |-- Long_Term_Fuel_Trim_Bank_1_pct: double
 |-- Long_Term_Fuel_Trim_Bank_2_pct: double
 |-- Datetime: timestamp
 |-- EngineType: string
 |-- Generalized_Weight: double
 |-- log_MAF: double
```
*(Note: Our pipeline standardizes these column names into `snake_case` format for Python compatibility).*

### 4. Testing Framework
To guarantee that the PySpark data transformations perfectly match the expected output format defined by the original Kaggle datasets, a robust testing framework using `pytest` is implemented.

#### Architecture
- **`conftest.py`**: Acts as the central nervous system, provisioning a single, shared PySpark `SparkSession` for all tests to reduce overhead. It also registers a custom `--full-data` flag.
- **`test_pipeline.py`**: Dynamically maps `PascalCase` column names from the Kaggle baseline CSVs into `snake_case` format before running schema and data comparisons.

#### Flexible Testing Modes
- **Rapid Validation (`make test`)**: Uses lightweight 10-row snapshots generated in the `samples/` folders to quickly verify that the final transformed column schemas perfectly match the Kaggle target schemas.
- **Rigorous Deep Check (`make test-full`)**: Processes the complete 18+ million row dataframes, standardizes both sides, sorts them, and uses PySpark 3.5's native `assertDataFrameEqual` to verify actual values row-by-row with built-in floating-point tolerance.
