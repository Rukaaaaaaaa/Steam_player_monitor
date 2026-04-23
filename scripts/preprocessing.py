import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("data/raw/steam_video_games.csv")

# Rename columns (adjust if needed)
df.columns = ["user_id", "game", "behavior", "value", "extra"]

# Keep only playtime rows
df = df[df["behavior"] == "play"]

# Clean data
df = df.dropna()
df = df.drop_duplicates()

# Rename playtime column
df = df.rename(columns={"value": "total_minutes"})

# Remove very small playtime (noise)
df = df[df["total_minutes"] > 5]

# -------- SPLIT INTO SESSIONS --------
rows = []

for _, row in df.iterrows():
    user = row["user_id"]
    game = row["game"]
    total_time = row["total_minutes"]

    # Random number of sessions
    num_sessions = np.random.randint(1, 5)

    # Split playtime
    session_times = np.random.dirichlet(np.ones(num_sessions)) * total_time

    for session_time in session_times:
        rows.append([user, game, round(session_time, 2)])

session_df = pd.DataFrame(rows, columns=["user_id", "game", "session_time"])

# -------- ADD TIMESTAMP --------
start = pd.Timestamp("2024-01-01")
end = pd.Timestamp("2024-01-07")

session_df["timestamp"] = [
    start
    + pd.Timedelta(seconds=int(np.random.randint(0, (end - start).total_seconds())))
    for _ in range(len(session_df))
]

# Sort by time (IMPORTANT)
session_df = session_df.sort_values(by="timestamp")

# Save
session_df.to_csv("data/processed/processed_data.csv", index=False)

print("Preprocessing done!")
