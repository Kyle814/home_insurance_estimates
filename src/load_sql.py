import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv


load_dotenv()

def get_engine():
    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT", "3306")
    db_name = os.getenv("DB_NAME")
    connection_string = f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    return create_engine(connection_string)

def load_data_to_sql():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, '..', 'data')
    freq_df = pd.read_csv(os.path.join(data_dir, "motor_freq.csv"))
    sev_df = pd.read_csv(os.path.join(data_dir, "motor_sev.csv"))
    
    freq_df.columns = [
        'id_pol', 'claim_nb', 'exposure', 'area', 'veh_power', 'veh_age', 
        'driv_age', 'bonus_malus', 'veh_brand', 'veh_gas', 'density', 'region'
    ]
    sev_df.columns = ['id_pol', 'claim_amount']
    

    # Removing orphaned claims
    valid_policy_ids = freq_df['id_pol'].unique()
    initial_claim_count = len(sev_df)
    
    # Keep only claims where the id_pol exists in the freq_df
    sev_df = sev_df[sev_df['id_pol'].isin(valid_policy_ids)]
    
    dropped_claims = initial_claim_count - len(sev_df)
    print(f"Dropped {dropped_claims} orphaned claims that had no matching policy.")
   
    engine = get_engine()
    
    #  Push Data to SQL
    
    freq_df.to_sql('policies', con=engine, if_exists='append', index=False, chunksize=10000)
    sev_df.to_sql('claims', con=engine, if_exists='append', index=False, chunksize=10000)
    
    print("Database load execution complete! Data is now relational.")

if __name__ == "__main__":
    load_data_to_sql()