# E-Commerce Sales Analytics Dashboard

An end-to-end business analytics project that cleans order data and presents sales and profit insights.

## Features
- Reproducible synthetic dataset generator (3,000 orders).
- Data cleaning and validation using pandas.
- Revenue, profit, order count, average order value and profit margin KPIs.
- Interactive filters and charts for time, category, region and products.
- SQL examples and automated tests.

## Stack
Python, pandas, NumPy, Plotly, Streamlit, SQLite SQL, pytest.

## Run on Windows
```cmd
python -m venv .venv
.venv\\Scripts\\activate
python -m pip install -r requirements.txt
python src/generate_data.py
python -m streamlit run app.py
```

All included/generated order data is synthetic and is not real company performance information.
