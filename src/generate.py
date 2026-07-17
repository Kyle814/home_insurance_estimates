import pandas as pd
import numpy as np
import os
from sklearn.datasets import fetch_openml

def fetch_actuarial_datasets():
    
    print("Connecting to OpenML to fetch freMTPL2freq (Policyholder/Exposure table)...")
    # OpenML ID 41214 corresponds to the French Motor Frequency dataset
    freq_data = fetch_openml(data_id=41214, as_frame=True, parser='auto')
    freq_df = freq_data.frame
    
    print("Connecting to OpenML to fetch freMTPL2sev (Claims/Severity table)...")
    # OpenML ID 41215 corresponds to the French Motor Severity dataset
    sev_data = fetch_openml(data_id=41215, as_frame=True, parser='auto')
    sev_df = sev_data.frame
    
    return freq_df, sev_df

def clean_and_format(freq_df: pd.DataFrame, sev_df: pd.DataFrame):
    
    freq_df['IDpol'] = freq_df['IDpol'].astype(int)
    sev_df['IDpol'] = sev_df['IDpol'].astype(int)
    
    # Strip whitespace from categorical variables if any exist
    categorical_cols = ['Area', 'VehGas', 'Region']
    for col in categorical_cols:
        if col in freq_df.columns:
            freq_df[col] = freq_df[col].astype(str).str.strip()
            
    return freq_df, sev_df

def save_to_data_directory(freq_df: pd.DataFrame, sev_df: pd.DataFrame):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, '..', 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    freq_path = os.path.join(data_dir, "motor_freq.csv")
    sev_path = os.path.join(data_dir, "motor_sev.csv")
    
    freq_df.to_csv(freq_path, index=False)
    sev_df.to_csv(sev_path, index=False)
    
    print(f"Data ingestion successful!")
    print(f"-> Frequency table saved to: {freq_path} ({len(freq_df)} rows)")
    print(f"-> Severity table saved to: {sev_path} ({len(sev_df)} rows)")

if __name__ == "__main__":
    freq, sev = fetch_actuarial_datasets()
    freq, sev = clean_and_format(freq, sev)
    save_to_data_directory(freq, sev)