import pandas as pd
from pyspark.sql import SparkSession

print("Pandas OK:", pd.__version__)

spark = SparkSession.builder \
    .master("local[*]") \
    .appName("AirlineEnvTest") \
    .getOrCreate()

print("Spark session created successfully")
spark.stop()
