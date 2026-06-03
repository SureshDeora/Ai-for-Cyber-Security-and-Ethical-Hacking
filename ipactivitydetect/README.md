# Suspicious IP Behavior Classifier

Machine learning model that classifies IP addresses as normal or suspicious based on network behavior features. Uses a Decision Tree classifier trained on connection patterns to detect anomalous network activity.

## What It Does

1. **Feature Analysis** — Evaluates IP behavior based on port count, connection timing, and blacklist status
2. **Classification** — Decision Tree model predicts whether an IP is `normal` or `suspicious`
3. **Real-time Prediction** — Accepts new IP behavior metrics and returns instant classification

## Features Used

| Feature | Description | Normal Range | Suspicious Range |
|---|---|---|---|
| `port_count` | Number of ports accessed | 2-7 | 40-55 |
| `avg_time_between_conn` | Average seconds between connections | 20-60 | 1-3 |
| `is_blacklisted` | IP found on threat intelligence lists | 0 | 1 |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python3 ml_basics.py
```

## How It Works

```
IP Behavior Metrics → Label Encoding → Train/Test Split → Decision Tree → Prediction
[55, 1, 1]  →  "suspicious"    (high ports, fast connections, blacklisted)
[3, 60, 0]  →  "normal"        (few ports, slow connections, clean)
```

- **LabelEncoder** converts text labels (`normal`/`suspicious`) to numbers for ML processing
- **Train/Test Split** uses 70% data for training, 30% for testing (`random_state=42` for reproducibility)
- **Decision Tree** (`max_depth=4`) learns decision rules to prevent overfitting

## Dataset

`ip_activity.csv` contains labeled IP behavior data with network activity features for classification.

## Tech Stack

- **Python** — Core language
- **scikit-learn** — Decision Tree classifier, Label Encoding, train/test split
- **Pandas** — Dataset loading and processing
