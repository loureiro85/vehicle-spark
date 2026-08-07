import os
import sys
import pandas as pd
import glob

# Constant number of rows for each sample
SAMPLE_SIZE = 10

def generate_samples(target_dir):
    """Generates a 10-row sample for every CSV file in the target directory."""
    # Find all CSV files in the target directory (ignoring subdirectories like 'samples')
    csv_files = glob.glob(os.path.join(target_dir, "*.csv"))
    
    if not csv_files:
        print(f"No CSV files found in {target_dir}")
        return

    # Create samples folder inside the target directory
    samples_dir = os.path.join(target_dir, "samples")
    os.makedirs(samples_dir, exist_ok=True)
    
    for file_path in csv_files:
        file_name = os.path.basename(file_path)
        sample_path = os.path.join(samples_dir, file_name)
        
        print(f"Sampling: {file_name} -> {sample_path}")
        
        # Read only the first N rows using pandas to save memory and time
        try:
            df = pd.read_csv(file_path, nrows=SAMPLE_SIZE)
            df.to_csv(sample_path, index=False)
        except Exception as e:
            print(f"Error processing {file_name}: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_samples.py <directory_1> <directory_2> ...")
        sys.exit(1)
        
    for directory in sys.argv[1:]:
        if os.path.isdir(directory):
            generate_samples(directory)
        else:
            print(f"Warning: {directory} is not a valid directory.")

if __name__ == "__main__":
    main()
