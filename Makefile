.PHONY: setup convert transform explore clean

# Virtual environment python and Java Home for PySpark
PYTHON = .venv/bin/python
JAVA_HOME_PATH := $(shell brew --prefix openjdk@17 2>/dev/null)
export JAVA_HOME = $(JAVA_HOME_PATH)

setup:
	@echo "Setting up Python virtual environment..."
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -r requirements.txt
	@echo "Setup complete!"

convert:
	@echo "Converting static Excel files to CSV..."
	$(PYTHON) convert_excel.py

transform:
	@echo "Running Data Transformation pipeline..."
	$(PYTHON) src/transform.py

explore:
	@if [ -z "$(FILE)" ]; then \
		echo "Error: Please provide a file path."; \
		echo "Usage: make explore FILE=<path_to_csv>"; \
		exit 1; \
	fi
	@echo "Exploring $(FILE)..."
	$(PYTHON) src/explore.py $(FILE)

samples:
	@echo "Generating 10-row samples for all data folders..."
	$(PYTHON) src/generate_samples.py data/raw/Git_VED/Data data/proc/Extracted data/raw/Kaggle_VED data/proc/Combustion data/proc/Electric

test:
	@echo "Running rapid schema and data type validation on samples..."
	$(PYTHON) -m pytest tests/ -v

test-full:
	@echo "Running rigorous row-by-row deep check on full datasets..."
	$(PYTHON) -m pytest tests/ -v --full-data

clean:
	@echo "Cleaning up generated files and virtual environment..."
	rm -rf .venv
	rm -rf data/proc/Combustion data/proc/Electric
	rm -f data/raw/Git_VED/Data/VED_Static_Data_ICE_HEV.csv
	rm -f data/raw/Git_VED/Data/VED_Static_Data_PHEV_EV.csv
	@echo "Clean complete!"

cluster-stop:
	@echo "Stopping all active Docker containers (including the Kind cluster)..."
	docker ps -q | xargs -r docker stop

all: setup convert transform
