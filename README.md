# LogWatch - Log Analysis & Error Detection System

## About
LogWatch is a Python-based project that analyzes application logs,
detects errors, and monitors log files in real time.

## Features
- Log classification: INFO, WARNING, ERROR, CRITICAL
- Error detection
- Real-time log monitoring
- Automatic error report generation
- Streamlit dashboard
- Pytest unit testing

## Technologies
- Python
- Streamlit
- Pandas
- Watchdog
- Pytest

## Installation

pip install -r requirements.txt

## Run Dashboard

streamlit run app.py

## Run Live Monitoring

python live_monitor.py

## Run Tests

pytest -v