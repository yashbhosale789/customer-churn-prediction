# Data: customer-churn-prediction

Data is never committed. Run commands from the repo root.

Telco Customer Churn (IBM sample data on Kaggle, about 7,000 rows):
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

```
pip install kaggle        # once, then add your API token from kaggle.com/settings
kaggle datasets download -d blastchar/telco-customer-churn -p data --unzip
```

Expected file: `WA_Fn-UseC_-Telco-Customer-Churn.csv` (check the name after download).
License shown by Kaggle: "Data files (c) Original Authors".
