import streamlit as st
import pandas as pd
import os
import time
from glob import glob

# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(page_title="Steam Player Monitoring Dashboard", layout="wide")

st.title("Steam Player Behavior Monitoring")
st.markdown("Real-time Big Data Streaming Dashboard")

# -----------------------------
# DATA LOADER
# -----------------------------

DATA_PATH = "output/live_data"


def load_data():
    files = glob(os.path.join(DATA_PATH, "*.csv"))

    if not files:
        return pd.DataFrame()

    dfs = []

    columns = ["user_id", "game", "session_time", "timestamp"]

    for file in files:
        try:
            df = pd.read_csv(file, header=None)

            # Skip malformed files
            if df.shape[1] != 4:
                continue

            df.columns = columns

            dfs.append(df)

        except:
            pass

    if not dfs:
        return pd.DataFrame()

    final_df = pd.concat(dfs, ignore_index=True)

    return final_df


# -----------------------------
# AUTO REFRESH LOOP
# -----------------------------

placeholder = st.empty()

while True:

    df = load_data()

    with placeholder.container():

        st.subheader("Live Metrics")

        if df.empty:
            st.warning("Waiting for streaming data...")
        else:

            # -----------------------------
            # CLEAN DATA
            # -----------------------------

            df["session_time"] = pd.to_numeric(df["session_time"], errors="coerce")

            df = df.dropna()

            # -----------------------------
            # KPI METRICS
            # -----------------------------

            total_sessions = len(df)
            total_players = df["user_id"].nunique()
            total_games = df["game"].nunique()
            total_playtime = round(df["session_time"].sum(), 2)

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Sessions", total_sessions)
            col2.metric("Active Players", total_players)
            col3.metric("Unique Games", total_games)
            col4.metric("Total Playtime", total_playtime)

            st.divider()

            # -----------------------------
            # TOP GAMES
            # -----------------------------

            st.subheader("Top Games")

            top_games = (
                df.groupby("game")["session_time"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )

            col1, col2 = st.columns([1, 1])

            with col1:
                st.dataframe(top_games)

            with col2:
                st.bar_chart(top_games)

            st.divider()

            # -----------------------------
            # TOP PLAYERS
            # -----------------------------

            st.subheader("Top Players")

            top_players = (
                df.groupby("user_id")["session_time"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )

            col3, col4 = st.columns([1, 1])

            with col3:
                st.dataframe(top_players)

            with col4:
                st.bar_chart(top_players)

            st.divider()

            # -----------------------------
            # ACTIVITY OVER TIME
            # -----------------------------

            st.subheader("Activity Over Time")

            df["timestamp"] = pd.to_datetime(df["timestamp"])

            activity = df.groupby(pd.Grouper(key="timestamp", freq="1h"))[
                "session_time"
            ].sum()

            st.line_chart(activity)

            st.success("Dashboard updating in real-time")

    time.sleep(3)
