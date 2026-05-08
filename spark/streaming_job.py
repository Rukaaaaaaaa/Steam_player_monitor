import os

os.environ["HADOOP_HOME"] = "C:/hadoop"
os.environ["PATH"] += ";C:/hadoop/bin"

from pyspark.sql import SparkSession
from pyspark.sql.types import *

# ---------------------------
# CREATE SPARK SESSION
# ---------------------------

spark = (
    SparkSession.builder.appName("PlayerBehaviorStreaming")
    .config("spark.sql.warehouse.dir", "file:///D:/tmp")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("WARN")

# ---------------------------
# DEFINE SCHEMA
# ---------------------------

schema = StructType(
    [
        StructField("user_id", StringType(), True),
        StructField("game", StringType(), True),
        StructField("session_time", DoubleType(), True),
        StructField("timestamp", TimestampType(), True),
    ]
)

# ---------------------------
# READ STREAMING DATA
# ---------------------------

df = (
    spark.readStream.option("header", True)
    .option("timestampFormat", "yyyy-MM-dd HH:mm:ss")
    .schema(schema)
    .csv("file:///D:/bigData/Steam_player_monitor/data/stream_input")
)

# ---------------------------
# WRITE RAW STREAM TO OUTPUT
# ---------------------------

query = (
    df.writeStream.outputMode("append")
    .format("csv")
    .option("path", "output/live_data")
    .option("checkpointLocation", "output/checkpoint_live_data")
    .start()
)

print("Streaming started...")

query.awaitTermination()
