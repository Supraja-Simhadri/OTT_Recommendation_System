# preprocess_logs.py
import pandas as pd

def preprocess_logs(file_path):
    df = pd.read_csv(file_path)
    df.dropna(inplace=True)
    df['view_timestamp'] = pd.to_datetime(df['view_timestamp'])
    return df
