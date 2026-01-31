import pandas as pd
import numpy as np
import datetime
import json
import math
import re

def etl(video_stream_df):

    current_year = datetime.datetime.now().year
    video_stream_df = video_stream_df[(video_stream_df['view_count']> 1000000) & \
  (video_stream_df['release_year'] >= (current_year - 7))] 

    video_stream_df = video_stream_df.sort_values(by='duration', ascending=True)

    video_stream_df = video_stream_df[['duration', 'genre', 'release_year', 'title', 'video_id', 'view_count']]
  
    return video_stream_df