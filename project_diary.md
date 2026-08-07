# PySpark Challenge - Project Diary

## 2026-08-07: Environment Setup

**Goal:** Setup the local environment for the PySpark Challenge.

**Actions Taken:**
- Reviewed the `challenge.md` requirements.
- Decided to use Docker Desktop, Helm, Kubectl, and Kind for the local cluster environment.
- Postponed the Kaggle dataset download to focus on software installation first.
- Attempted to install all software via Homebrew. 
- **Note:** Docker Desktop installation via Homebrew Cask requires an administrator password, which caused the automated process to fail. We pivoted to installing Helm, Kubectl, and Kind first, leaving Docker Desktop for manual installation by the user.

**Next Steps:**
- Complete the installation of Helm, Kubectl, and Kind.
- Have the user manually install Docker Desktop.
- Verify all software installations.
- Proceed to dataset downloading.

*Update: User installed Docker Desktop. Verified Docker, Helm, Kubectl, and Kind versions successfully.*
*Update 2: Formatted challenge.md and successfully cloned the VED dataset GitHub repository.*
*Update 3: Initialized a local Git repository, created a .gitignore for the datasets, and pushed the code to GitHub (loureiro85/vehicle-spark).*
*Update 4: Extracted the Kaggle VED dataset from Downloads into the local Kaggle_VED/ directory.*
*Update 5: Converted static Excel files to CSV for initial data exploration. Our specific goal is to explore the dataset similarly to a `pandas.describe()` function to understand the statistical distributions.*
*Update 6: Built the PySpark transformation pipeline (`src/transform.py`) to process raw Git telemetry data, engineer features, and segregate the final output into Combustion and Electric datasets.*
*Update 7: Standardized the repository structure by moving all datasets into a centralized, git-ignored `data/raw/` and `data/proc/` structure.*
*Update 8: Created a `Makefile` to streamline environment setup, PySpark data transformations, and exploration.*
*Update 9: Developed a rapid sampling script (`src/generate_samples.py`) to automate creating lightweight 10-row CSV snapshots.*
*Update 10: Integrated a robust Pytest suite using custom `SparkSession` fixtures and `assertDataFrameEqual` to rigorously verify the pipeline outputs perfectly match the Kaggle baseline.*
*Update 11: Debugged and successfully deployed the Spark Operator to the local Kubernetes cluster. The verbatim terminal history is recorded below:*
<details>
<summary>Terminal History (Spark Operator Setup)</summary>

```bash
kubectl get sparkapplication -n spark-operator
kubectl describe spark-pi-python -n spark-operator
kubectl describe sparkapplication -n spark-operator
kubectl get sparkapplication -n spark-operator
kubectl logs spark-operator-controller-b75dc96c6-gcp6g -n spark-operator
kubectl get sa -n spark-operator
helm upgrade spark-operator spark-operator/spark-operator \
    --namespace spark-operator \
    --create-namespace \
    --values=values.yaml
kubectl get sa
helm uninstall spark-operator \
  --namespace spark-operator
kubectl get namespaces
kubectl delete namespace spark-operator
helm get values spark-operator \
  --namespace spark-operator \
  -a
helm install spark-operator spark-operator/spark-operator \
    --namespace spark-operator \
    --create-namespace \
    --values=values.yaml
kubectl describe spark-operator-controller-56648fc74b-vnknn
kubectl describe spark-operator-controller-56648fc74b-vnknn -n spark-operator
kubectl describe pod spark-operator-controller-56648fc74b-vnknn -n spark-operator
kubectl delete pod --all -n spark-operator
helm uninstall spark-operator \
  --namespace spark-operator
helm install spark-operator spark-operator/spark-operator \
  --namespace spark-operator \
  --create-namespace \
  --version 2.5.0
kubectl get sa -n spark-operator
kubectl get sa
helm upgrade spark-operator spark-operator/spark-operator \
  --namespace spark-operator \
  --create-namespace \
  --version 2.5.0 \
  --set serviceAccount.create=true \
  --set serviceAccount.name=spark-operator \
  --set spark.jobNamespaces="{spark-operator}" \
  --set sparkJobNamespace=spark-operator
kubectl get sa -n spark-operator
kubectl get pods -n spark-operator -w
kubectl apply -f spark-demo.yaml -n spark-operator
```
</details>

## Architecture & Technology Stack

To run PySpark on a cloud-like distributed environment locally, we use these tools in a stack:

1. **Docker**: This is the foundation. Docker allows us to run isolated applications in "containers". Every node in our local cluster will be running as a Docker container.
2. **Kind (Kubernetes IN Docker)**: While Kubernetes normally runs on bare-metal servers or cloud virtual machines, `kind` cleverly uses Docker containers to simulate Kubernetes "nodes". It allows us to spin up a fully functioning Kubernetes cluster entirely on your local machine using Docker.
3. **Kubectl (Kubernetes Command-Line Tool)**: Once `kind` has created the Kubernetes cluster, we need a way to talk to it. `kubectl` is the CLI tool used to send commands to the Kubernetes API to inspect, manage, and deploy resources (like our Spark cluster) onto it.
4. **Helm**: This is the package manager for Kubernetes (think of it as Homebrew, but for Kubernetes). Setting up a complex distributed application like PySpark manually on Kubernetes requires writing dozens of complex YAML files. Helm simplifies this by letting us install pre-configured "charts" (templates) that deploy the entire PySpark application and all its dependencies with a single command. 

**In short:**
**Docker** provides the runtime → **Kind** builds a local Kubernetes cluster on top of Docker → **Kubectl** lets us communicate with that cluster → **Helm** lets us easily install PySpark into the cluster.
