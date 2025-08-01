from faker import Faker
import pandas as pd

fake = Faker()

def generate_fake_data(num_rows=5):
    data = [{
        "name": fake.name(),
        "address": fake.address().replace("\n", ", "),
        "email": fake.email()
    } for _ in range(num_rows)]
    return pd.DataFrame(data)
