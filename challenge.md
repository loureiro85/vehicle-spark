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
