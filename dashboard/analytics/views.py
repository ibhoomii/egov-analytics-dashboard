from django.shortcuts import render
import pandas as pd
import os
from sklearn.linear_model import LinearRegression
import numpy as np

def dashboard(request):

    dataset_path = os.path.join("..","dataset","egov_services_usage.csv")

    df = pd.read_csv(dataset_path)

    service_usage = df.groupby("Service")["Users"].sum()

    services = list(service_usage.index)
    users = list(service_usage.values)

    most_used = service_usage.idxmax()
    least_used = service_usage.idxmin()

    # ML Prediction for DigiLocker

    service = "DigiLocker"

    service_data = df[df["Service"] == service]

    yearly = service_data.groupby("Year")["Users"].sum().reset_index()

    X = yearly["Year"].values.reshape(-1,1)
    y = yearly["Users"].values

    model = LinearRegression()
    model.fit(X,y)

    future_years = np.array([2025,2026,2027]).reshape(-1,1)
    prediction = model.predict(future_years)

    years = [2025,2026,2027]
    predictions = prediction.tolist()

    context = {
        "services":services,
        "users":users,
        "most_used":most_used,
        "least_used":least_used,
        "years":years,
        "predictions":predictions
    }

    return render(request,"dashboard.html",context)