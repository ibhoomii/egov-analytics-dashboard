from django.shortcuts import render
import pandas as pd
import os
from django.http import HttpResponse
from sklearn.linear_model import LinearRegression
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

data_path = os.path.join(BASE_DIR,"dataset","egov_services_usage.csv")

df = pd.read_csv(data_path)
def apply_filters(request, data):

    state = request.GET.get("state")
    service = request.GET.get("service")
    year = request.GET.get("year")

    if state:
        data = data[data["State"] == state]

    if service:
        data = data[data["Service"] == service]

    if year:
        data = data[data["Year"] == int(year)]

    return data
def state_detail(request, state_name):

    state_data = df[df["State"] == state_name]

    total_users = int(state_data["Users"].sum())

    total_transactions = int(state_data["Transactions"].sum())

    service_usage = state_data.groupby("Service")["Users"].sum()

    services = list(service_usage.index)

    users = list(service_usage.values)

    return render(request,"state_detail.html",{

    "state":state_name,

    "total_users":total_users,

    "total_transactions":total_transactions,

    "services":services,

    "users":users

    })



def overview(request):

    data = apply_filters(request,df)

    total_users = int(data["Users"].sum())

    total_transactions = int(data["Transactions"].sum())

    service_usage = data.groupby("Service")["Users"].sum()

    services = list(service_usage.index)

    users = list(service_usage.values)

    top_services = service_usage.sort_values(ascending=False).head(5)

    states = list(df["State"].unique())

    services_list = list(df["Service"].unique())

    years = list(df["Year"].unique())

    return render(request,"overview.html",{

    "total_users":total_users,

    "total_transactions":total_transactions,

    "services":services,

    "users":users,

    "top_services":top_services,

    "states":states,

    "services_list":services_list,

    "years":years

    })


def trends(request):

    data = apply_filters(request,df)

    yearly = data.groupby("Year")["Users"].sum()

    years = list(yearly.index)

    users = list(yearly.values)

    return render(request,"trends.html",{

    "years":years,

    "users":users

    })


def states(request):

    filtered = apply_filters(request, df)

    state_usage = filtered.groupby("State")["Users"].sum()

    state_data = state_usage.to_dict()

    top_states = state_usage.sort_values(ascending=False).head(10)

    states = list(df["State"].unique())
    services_list = list(df["Service"].unique())
    years = sorted(list(df["Year"].unique()))

    return render(request,"states.html",{

        "state_data":state_data,
        "top_states":top_states,

        "states":states,
        "services_list":services_list,
        "years":years

    })


def comparison(request):

    service_usage = df.groupby("Service")["Users"].sum()

    services = list(service_usage.index)

    users = list(service_usage.values)

    most_used = service_usage.idxmax()

    least_used = service_usage.idxmin()

    return render(request,"comparison.html",{

    "services":services,

    "users":users,

    "most_used":most_used,

    "least_used":least_used

    })


def insights(request):

    service = "DigiLocker"

    service_data = df[df["Service"] == service]

    yearly = service_data.groupby("Year")["Users"].sum().reset_index()

    X = yearly["Year"].values.reshape(-1,1)

    y = yearly["Users"].values

    model = LinearRegression()

    model.fit(X,y)

    future_years = np.array([2025,2026,2027]).reshape(-1,1)

    prediction = model.predict(future_years)

    predictions = prediction.tolist()

    insights = [

    "UMANG most used service",

    "DigiLocker high growth in Maharashtra",

    "Some services rarely used",

    "Urban states adopt digital services faster"

    ]

    return render(request,"insights.html",{

    "years":[2025,2026,2027],

    "predictions":predictions,

    "insights":insights

    })


def download_report(request):

    response = HttpResponse(content_type='text/csv')

    response['Content-Disposition'] = 'attachment; filename=egov_report.csv'

    df.to_csv(path_or_buf=response,index=False)

    return response