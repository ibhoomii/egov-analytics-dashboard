import pandas as pd
import random

services = ["DigiLocker", "UMANG", "BHIM", "AarogyaSetu"]
states = [
    "Maharashtra","Karnataka","Delhi","Gujarat","Tamil Nadu",
    "Uttar Pradesh","Rajasthan","Kerala","Punjab","West Bengal"
]

years = [2020,2021,2022,2023,2024]

data = []

for i in range(1200):

    service = random.choice(services)
    state = random.choice(states)
    year = random.choice(years)

    users = random.randint(50000,1500000)
    transactions = users * random.randint(1,4)

    data.append([service,year,state,users,transactions])

df = pd.DataFrame(data, columns=[
    "Service","Year","State","Users","Transactions"
])
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

file_path = os.path.join(BASE_DIR, "dataset", "egov_services_usage.csv")

df.to_csv(file_path, index=False)
print("Dataset created with",len(df),"rows")