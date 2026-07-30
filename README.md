# SaaS Observability & Performance Degradation Engine

An end-to-end data analytics pipeline demonstrating how cloud system performance degrades and impacts business revenue segments. Built to mirror data analytics patterns used at enterprise observability platforms like Datadog.

## 📊 Live Interactive Dashboard
👉 [View the Interactive Looker Studio Dashboard](https://datastudio.google.com/s/k57HwB_WAPE)

## 🎯 Project Objective
Correlate high-volume cloud application log data (API endpoints, server status codes) and performance metrics (response latency percentiles) against corporate customer tiers (`Free`, `Growth`, `Enterprise`) to pinpoint revenue-at-risk from platform instability.

## 🎛️ Tech Stack
* **Data Synthesis**: Python (Pandas, Faker)
* **Data Warehouse**: Google BigQuery
* **Visualization Layer**: Google Looker Studio

## 📈 Key Insights Discovered
* **The Percentile Trap**: While average latency remained healthy and flat (~270ms) across all business segments, the **P99 latency metric exposed massive hidden spikes exceeding 3.2 seconds** for all user segments, including high-paying Enterprise customers.
* **Degraded Tiers**: Free and Growth tiers suffered from a brutal **10.5% system error rate (HTTP 500)**, while Enterprise accounts successfully routing through premium infrastructure remained stable at a 2.01% error rate.
