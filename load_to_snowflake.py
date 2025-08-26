# load_to_snowflake.py
import pandas as pd
from sqlalchemy import create_engine

def load_to_snowflake(df, table_name, connection_string):
    engine = create_engine(connection_string)
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
