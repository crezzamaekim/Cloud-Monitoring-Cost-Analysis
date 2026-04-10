import pandas as pd
from prometheus_client import start_http_server, Gauge
import time

# 1. Define the Cost Gauge (The metric Prometheus will see)
cloud_cost_metric = Gauge('cloud_estimated_cost_dollars', 'Estimated Cloud Cost in USD')

def calculate_costs():
    # Simulation Data
    data = {
        "Service": ["Compute", "Storage", "Network"],
        "Usage": [120, 500, 80],
        "Cost_per_unit": [0.05, 0.02, 0.01]
    }
    
    df = pd.DataFrame(data)
    df["Total_Cost"] = df["Usage"] * df["Cost_per_unit"]
    
    total = df["Total_Cost"].sum()
    print(df)
    print(f"Current Estimated Cost: ${total}")
    
    # Send the total to our Prometheus metric
    cloud_cost_metric.set(total)

if __name__ == "__main__":
    # Start the Prometheus exporter on port 8001 
    # (We use 8001 because port 8000 is used by your Day 3 app)
    start_http_server(8001)
    print("Cost Exporter running on port 8001...")
    
    while True:
        calculate_costs()
        time.sleep(30) # Recalculate every 30 seconds
