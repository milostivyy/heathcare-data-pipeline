from generate_data import generate_data
from transform import clean_data
from load import load_to_db
from query import run_queries

def run_pipeline():
    generate_data()
    clean_data("data/raw/patient_data.csv", "data/cleaned_data.csv")
    load_to_db("data/cleaned_data.csv")
    run_queries()


if __name__ == "__main__":
    run_pipeline()