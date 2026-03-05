import pandas as pd

# load dataset
df = pd.read_csv("../dataset/egov_services_usage.csv")

print("Dataset Preview")
print(df.head())

# total users per service
service_usage = df.groupby("Service")["Users"].sum()

print("\nTotal Users Per Service")
print(service_usage)

# most used service
most_used = service_usage.idxmax()

print("\nMost Used Service:", most_used)

# least used service
least_used = service_usage.idxmin()

print("\nLeast Used Service:", least_used)
import matplotlib.pyplot as plt

service_usage.plot(kind="bar")

plt.title("Government Service Usage")
plt.xlabel("Service")
plt.ylabel("Total Users")

plt.show()
from sklearn.linear_model import LinearRegression
import numpy as np

service = "DigiLocker"

service_data = df[df["Service"] == service]

X = service_data["Year"].values.reshape(-1,1)
y = service_data["Users"].values

model = LinearRegression()
model.fit(X,y)

prediction = model.predict([[2025]])

print("Predicted Users in 2025:", int(prediction[0]))