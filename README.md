Cloud Monitoring & Cost Analytics Dashboard 
Crezza Del Puerto


# Project Overview
A comprehensive DevOps monitoring stack for a Python Flask application. This project integrates Prometheus, Grafana, cAdvisor, and Node Exporter to track system performance and real-time operational costs.

# Metrics Tracked
# Infrastructure & Containers
* **CPU & Memory Usage:** Monitoring hardware limits and container health.
* **Disk I/O:** Tracking database and storage performance.

# Application Performance
* **Request Rate:** Measuring user traffic.
* **Error Rate:** Real-time tracking of 4xx and 5xx status codes.
* **Latency:** Monitoring response times to ensure user experience.

### Cost Analytics
* **Estimated Monthly Cost:** Predicts cloud infrastructure spending.
* **Cost per Service:** Breaks down the budget by individual container resource usage.
* **Cost per Request:** The exact cost of a single user click based on hourly operational overhead.

## How to Run
1. Clone this repository.
2. Ensure Docker and Docker Compose are installed.
3. Run `docker-compose up -d`.
4. Access Grafana at `localhost:3000`.
5. Import the JSON dashboard located in `/grafana/dashboards/`.
