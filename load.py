import sqlite3
import pandas as pd
def load_to_db(csv_path):
    conn=sqlite3.connect("healthcare.db")
    df=pd.read_csv(csv_path)
    df.to_sql("patients",conn,if_exists="replace",index=False)
    conn.close()
    print("Data loaded to db")