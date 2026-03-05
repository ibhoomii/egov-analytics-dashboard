from django.shortcuts import render
import pandas as pd
import os

def dashboard(request):

    dataset_path = os.path.join("..", "dataset", "egov_services_usage.csv")
    df = pd.read_csv(dataset_path)

    service_usage = df.groupby("Service")["Users"].sum()

    services = list(service_usage.index)
    users = list(service_usage.values)

    most_used = service_usage.idxmax()
    least_used = service_usage.idxmin()

    context = {
        "services": services,
        "users": users,
        "most_used": most_used,
        "least_used": least_used
    }

    return render(request, "dashboard.html", context)