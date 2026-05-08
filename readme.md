# 🎮 Steam Player Behavior Monitoring System

Demo video: https://www.youtube.com/watch?v=0hAfvUWNSu4

## 📌 Project Overview

This project is a **real-time Big Data analytics system** that monitors and analyzes player behavior using Steam gaming activity data.

The system simulates real-time streaming from a static dataset by generating artificial timestamps and sending data continuously in small batches. The streaming data is processed using Apache Spark Structured Streaming and visualized through a live dashboard built with Streamlit.

---

# 🎯 Objectives

- Build a distributed real-time data processing pipeline
- Simulate realistic streaming behavior from static data
- Analyze player activity and gaming trends
- Visualize continuously updated metrics through a dashboard UI

---

# 🧠 Features

✅ Data preprocessing and timestamp generation
✅ Real-time streaming simulation using micro-batches
✅ Distributed stream processing with Apache Spark
✅ Live dashboard with continuously updated metrics
✅ Player activity analysis and visualization

---

# 🏗️ System Architecture

```text
Steam Dataset
      ↓
Data Preprocessing
      ↓
Batch Generation
      ↓
Streaming Simulator
      ↓
Apache Spark Streaming
      ↓
Processed Output
      ↓
Streamlit Dashboard
```

---

# 📂 Project Structure

```text
Steam_player_monitor/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── stream_batches/
│   └── stream_input/
│
├── output/
│   ├── live_data/
│   └── checkpoint_live_data/
│
├── scripts/
│   └── preprocessing.py
│
├── simulator/
│   ├── stream_simulator.py
│   └── send_stream.py
│
├── spark/
│   └── streaming_job.py
│
├── requirements.txt
└── README.md
```

---

# 📊 Dataset

Dataset used:

- Steam Video Games Dataset

Dataset contains:

- User ID
- Game Name
- Playtime Information

Original dataset does not contain streaming timestamps, so artificial timestamps were generated during preprocessing.

---

# ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Apache Spark (PySpark)
- Structured Streaming
- Streamlit

---

# 🔄 Data Processing Pipeline

## 1. Data Preprocessing

The raw dataset is cleaned and transformed:

- Remove invalid data
- Generate artificial timestamps
- Create session-based activity records

Output:

```text
processed_data.csv
```

---

## 2. Batch Simulation

Processed data is split into smaller chunks to simulate real-time streaming behavior.

Example:

```text
batch_0.csv
batch_1.csv
batch_2.csv
```

---

## 3. Streaming Simulation

A Python simulator continuously sends batch files into the streaming input directory with delay intervals.

This simulates:

- Frequent system updates
- Real-time player activity

---

## 4. Distributed Stream Processing

Apache Spark Structured Streaming continuously reads incoming data and stores processed streaming output.

---

## 5. Dashboard Visualization

The Streamlit dashboard continuously updates and displays:

- Total sessions
- Active players
- Total playtime
- Most played games
- Most active players
- Activity trends over time

---

# 🚀 How To Run

## Step 1 — Install dependencies

```bash
pip install -r requirements.txt
```

---

## Step 2 — Preprocess dataset

```bash
python scripts/preprocessing.py
```

---

## Step 3 — Create streaming batches

```bash
python simulator/stream_simulator.py
```

---

## Step 4 — Start Spark Streaming

```bash
python spark/streaming_job.py
```

---

## Step 5 — Start Streaming Simulator

Open another terminal:

```bash
python simulator/send_stream.py
```

---

## Step 6 — Run Dashboard

Open another terminal:

```bash
python -m streamlit run dashboard/app.py
```

---

# 📈 Dashboard Features

The dashboard provides real-time visualization including:

- Live KPI metrics
- Top games analysis
- Top players analysis
- Activity timeline charts
- Continuous auto-refresh updates

---

# 📌 Key Big Data Concepts Demonstrated

- Distributed Computing
- Structured Streaming
- Stream Processing
- Micro-batch Simulation
- Real-time Analytics
- Data Visualization

---

# ⚠️ Important Notes

- Hadoop `winutils.exe` is required on Windows
- Spark output folders should be cleaned before rerunning
- Streaming jobs run continuously until manually stopped

---

# 🔮 Future Improvements

Potential future enhancements:

- Apache Kafka integration
- Real-time alerts
- Machine learning prediction
- Cloud deployment
- Advanced analytics dashboard

---

# 👤 Author

Vu Phung Trung Kien

---

# 📄 Conclusion

This project demonstrates how static datasets can be transformed into a realistic real-time analytics system using Big Data technologies. The system successfully simulates streaming player activity, processes data continuously using Apache Spark, and visualizes insights through an interactive dashboard.
