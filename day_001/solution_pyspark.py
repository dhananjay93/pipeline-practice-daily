from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql import Window as W
import pyspark
from datetime import datetime
import json

spark = SparkSession.builder.appName('run-pyspark-code').getOrCreate()

def etl(video_stream_df):
  
  current_year = datetime.now().year
  
  video_stream_df = video_stream_df.filter(
    (F.col("view_count") > 1_000_000) &
    (F.col("release_year") >= (current_year - 7))
  ).orderBy(F.col("duration").asc())\
  .select("duration", "genre", "release_year", "title", "video_id", "view_count")

  return video_stream_df