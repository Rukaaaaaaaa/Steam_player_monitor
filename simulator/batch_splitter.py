import pandas as pd
import os

input_path = "data/processed/processed_data.csv"
output_dir = "data/stream_batches"

os.makedirs(output_dir, exist_ok=True)

df = pd.read_csv(input_path)

batch_size = 100  # adjust if needed

for i in range(0, len(df), batch_size):
    batch = df.iloc[i : i + batch_size]
    batch.to_csv(f"{output_dir}/batch_{i//batch_size}.csv", index=False)

print("Batch files created!")
