# Cryptocurrency Market Intelligence ETL Pipeline

## Project Overview

This project implements an automated ETL (Extract, Transform, Load) pipeline for cryptocurrency market data using the CoinGecko API.

The pipeline extracts real-time cryptocurrency information, transforms and cleans the data, stores it in a PostgreSQL database, and visualizes trends using Power BI.

The workflow is automatically scheduled using Windows Task Scheduler.

---

## Technologies Used

* Python
* PostgreSQL
* Power BI
* Windows Task Scheduler
* Pandas

---

## Architecture

CoinGecko API
→ Extract
→ Transform
→ Load
→ PostgreSQL
→ Power BI Dashboard

---

## ETL Process

### Extract

Data is collected from the CoinGecko API.

Collected fields include:

* Coin Name
* Symbol
* Current Price
* Market Capitalization
* Trading Volume
* 24-Hour Price Change

### Transform

Data cleaning includes:

* Removing null values
* Selecting relevant columns
* Standardizing column names
* Adding extraction timestamps

### Load

Cleaned data is loaded into PostgreSQL and appended to the historical dataset.

---

## Automation

The ETL pipeline is executed automatically using Windows Task Scheduler on an hourly schedule.

This allows continuous collection of cryptocurrency market information and supports trend analysis over time.

---

## Database Schema

Table: crypto_market

Columns:

* coin_id
* symbol
* name
* price
* market_cap
* volume
* change_24h
* extraction_time

---

## Power BI Dashboard

The dashboard provides:

* Cryptocurrency price trends
* Market capitalization rankings
* Trading volume analysis
* Top gainers and losers

---

## How to Run

1. Create a virtual environment

python -m venv venv

2. Activate the environment

venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Run the ETL pipeline

python src/run_pipeline.py

---

## Author

Cem Oruc - 25051574 - cem.oruc@euruni.edu
