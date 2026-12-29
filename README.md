# AAVAIL Revenue Forecasting & Production ML Pipeline

An end-to-end machine learning workflow for AAVAIL revenue forecasting, built for the IBM AI Enterprise Workflow Capstone. This repository includes data ingestion, daily revenue aggregation, baseline regression modeling, a Flask REST API with request logging, automated unit tests, and Docker containerization.

## Project Structure

```text
aavail-capstone/
├── README.md           # Project overview, usage instructions, and sample output
├── model.py            # Data ingestion, preprocessing, training, and prediction
├── app.py              # Flask REST API (/health, /predict) with logging
├── test_api.py         # Unit tests for API endpoints
├── requirements.txt    # Python dependencies
└── Dockerfile          # Container image configuration
