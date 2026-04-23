# 🎮 Real-time Player Behavior Monitoring System

## 📌 Overview

This project implements a **real-time data processing system** to analyze player behavior using game activity data.
It simulates streaming data from a static dataset and processes it using **Apache Spark Structured Streaming**.

The system tracks:

- Player activity patterns
- Most played games
- Most active users
- Time-based behavior trends

---

## 🎯 Objectives

- Simulate real-time data streaming from batch data
- Apply distributed stream processing using Spark
- Extract meaningful insights about player behavior
- Demonstrate a complete Big Data pipeline

---

## 🗂️ Project Structure

```
player-behavior-streaming/
│
├── data/
│   ├── raw/               # Original dataset
│   ├── processed/         # Cleaned + timestamped data
│   ├── stream_batches/    # Split batch files
│   └── stream_input/      # Streaming input folder (Spark reads here)
│
├── scripts/
│   └── preprocessing.py   # Data preprocessing script
│
├── simulator/
│   ├── stream_simulator.py # Batch creation
│   └── send_stream.py      # Real-time data sender
│
├── spark/
│   └── streaming_job.py   # Spark streaming job
│
├── output/                # Results / logs
└── README.md
```

---

## 📊 Dataset

This project uses a public dataset from Kaggle:

- Steam Video Games dataset (`steam_video_games.csv`)
- Contains:
  - User ID
  - Game name
  - Playtime

---

## ⚙️ System Architecture

```
Raw Dataset → Preprocessing → Batch Files → Simulator → Spark Streaming → Output
```

---

## 🔄 Data Processing Workflow

### 1. Preprocessing

- Clean dataset (remove nulls, duplicates)
- Convert playtime into **sessions**
- Generate **synthetic timestamps**
- Output:

  ```
  processed_data.csv
  ```

---

### 2. Batch Simulation

- Split processed data into small files (50–100 rows each)
- Stored in:

  ```
  data/stream_batches/
  ```

---

### 3. Real-time Simulation

- A Python script sends batch files one by one with delay
- Simulates real-time streaming

---

### 4. Stream Processing (Spark)

- Reads data from:

  ```
  data/stream_input/
  ```

- Performs:
  - Aggregation (top games, top players)
  - Time-based analysis (activity per window)

---

## 🚀 How to Run

### 1. Preprocess data

```bash
python scripts/preprocessing.py
```

---

### 2. Create batch files

```bash
python simulator/stream_simulator.py
```

---

### 3. Start Spark streaming

```bash
python spark/streaming_job.py
```

---

### 4. Run simulator (in another terminal)

```bash
python simulator/send_stream.py
```

---

## 📈 Output

The system prints real-time results in console:

- Most played games
- Most active players
- Activity trends over time

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Apache Spark (PySpark)
- Structured Streaming

---

## ⚠️ Notes

- Streaming jobs run continuously until manually stopped (`Ctrl + C`)
- On Windows, `winutils.exe` is required for Hadoop compatibility
- Use absolute paths (`file:///`) for Spark file streaming

---

## 🧠 Key Concepts Demonstrated

- Real-time data simulation
- Stream processing
- Window-based aggregation
- Distributed computing

---

## 📌 Conclusion

This project demonstrates how batch data can be transformed into a **real-time analytics system**, providing insights into player behavior using scalable Big Data technologies.

---

## 👤 Author

Vu Phung Trung Kien
