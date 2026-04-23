import os
import time
import shutil

source_dir = "data/stream_batches"
target_dir = "data/stream_input"

os.makedirs(target_dir, exist_ok=True)

files = sorted(os.listdir(source_dir))

print("Starting streaming...")

for file in files:
    src = os.path.join(source_dir, file)
    dst = os.path.join(target_dir, file)

    shutil.copy(src, dst)
    print("Sent:", file)

    time.sleep(2)  # simulate real-time delay

print("Streaming finished!")
