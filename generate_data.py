from faker import Faker
import pandas as pd
import os

fake = Faker()

def generate_data(n=1000):
    os.makedirs("data/raw", exist_ok=True)

    data = []
    for _ in range(n):
        data.append({
            "patient_id": fake.uuid4(),
            "name": fake.name(),
            "age": fake.random_element(elements=[fake.random_int(0,90), None]),
            "city": fake.city(),
            "disease": fake.random_element(elements=("Diabetes", "Cancer", "Flu")),
            "billing_amount": fake.random_int(500, 10000),
            "admission_date": fake.date()
        })

    df = pd.DataFrame(data)
    df.to_csv("data/raw/patient_data.csv", index=False)

    print("Fake data generated!")

if __name__ == "__main__":
    generate_data()