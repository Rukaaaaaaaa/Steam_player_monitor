import os

os.environ["HADOOP_HOME"] = "C:/hadoop"
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = (
    SparkSession.builder.appName("PlayerBehaviorStreaming")
    .config("spark.sql.warehouse.dir", "file:///D:/tmp")
    .getOrCreate()
)

# Create Spark session
spark = SparkSession.builder.appName("PlayerBehaviorStreaming").getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# Define schema (IMPORTANT)
schema = StructType(
    [
        StructField("user_id", StringType(), True),
        StructField("game", StringType(), True),
        StructField("session_time", DoubleType(), True),
        StructField("timestamp", TimestampType(), True),
    ]
)

# Read stream from folder
df = (
    spark.readStream.option("header", True)
    .option("timestampFormat", "yyyy-MM-dd HH:mm:ss")
    .schema(schema)
    .csv("file:///D:/bigData/lasterm/data/stream_input")
)

# ---------------------------
# 🔥 1. Most played games
# ---------------------------
top_games = (
    df.groupBy("game")
    .agg(sum("session_time").alias("total_playtime"))
    .orderBy(desc("total_playtime"))
)

# ---------------------------
# 🔥 2. Most active players
# ---------------------------
top_players = (
    df.groupBy("user_id")
    .agg(sum("session_time").alias("total_time"))
    .orderBy(desc("total_time"))
)

# ---------------------------
# 🔥 3. Activity over time
# ---------------------------
activity = df.groupBy(window("timestamp", "1 hour")).agg(
    sum("session_time").alias("total_activity")
)

# ---------------------------
# OUTPUT (console)
# ---------------------------

query1 = (
    top_games.writeStream.outputMode("complete")
    .format("console")
    .option("truncate", False)
    .start()
)

query2 = (
    top_players.writeStream.outputMode("complete")
    .format("console")
    .option("truncate", False)
    .start()
)

query3 = (
    activity.writeStream.outputMode("complete")
    .format("console")
    .option("truncate", False)
    .start()
)

spark.streams.awaitAnyTermination()
