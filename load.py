from sqlalchemy import create_engine
import pandas as pd
def load_to_db(csv_path):
    engine=create_engine(
        "postgresql://postgres:manu1234@localhost:5432/healthcare"

    )
    df=pd.read_csv(csv_path)
    df.to_sql("patients",engine,if_exists="replace",index=False)
    print("Data loaded to db")