# eGov Analytics Dashboard

A Django-based analytics dashboard for exploring and comparing e-Governance service usage across Indian states. The application loads a CSV dataset and provides summary views, state details, trends, service comparison, insights, and report download functionality.

## Features

- Overview of total users and transactions
- Filter data by state, service, and year
- View trends in user adoption over time
- Compare service usage across services
- Inspect state-level usage details
- Download the full dataset as a CSV report
- Basic insights and linear regression predictions for DigiLocker usage

## Dataset

The project loads its dataset from `dataset/egov_services_usage.csv`.
The CSV contains the following columns:

- `Service`
- `Year`
- `State`
- `Users`
- `Transactions`

## Requirements

- Python 3.11+ (recommended)
- Django 5.2.x
- pandas
- scikit-learn
- numpy

## Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv env
   env\Scripts\activate
   ```

2. Install required Python packages:
   ```bash
   python -m pip install django pandas scikit-learn numpy
   ```

3. Navigate to the Django project directory:
   ```bash
   cd dashboard
   ```

4. Apply migrations (optional, the current app does not rely on custom models):
   ```bash
   python manage.py migrate
   ```

## Running the Application

Start the Django development server:

```bash
python manage.py runserver
```

Open the dashboard in your browser at `http://127.0.0.1:8000/`.

## Application Pages

- `/` – Overview dashboard
- `/trends/` – Yearly user trends
- `/states/` – State-level usage comparison
- `/state/<state_name>/` – Detail page for a single state
- `/comparison/` – Service usage comparison
- `/insights/` – Insights and future predictions
- `/download/` – Download the dataset as `egov_report.csv`

## Project Structure

- `dashboard/` — Django project root
- `dashboard/analytics/` — Django application containing views and URLs
- `dashboard/templates/` — HTML templates for the dashboard pages
- `dashboard/static/` — Static assets and geoJSON data
- `dataset/egov_services_usage.csv` — Source dataset used by the dashboard

## Notes

- The dashboard reads data directly from the CSV file at startup.
- The insights page currently generates future user predictions for `DigiLocker` using a simple linear regression model.
- This repository is primarily intended as a demonstration of interactive analytics over e-Gov service usage data.
