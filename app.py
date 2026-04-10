from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# This line handles all the Prometheus logic for you!
# It will expose metrics at http://localhost:5000/metrics
metrics = PrometheusMetrics(app)

# Standard Flask Routes
@app.route("/")
def home():
    return "Cloud Service Running"

@app.route("/contact")
def contact():
    return "Contact us at support@cloud-internship.com"

if __name__ == "__main__":
    # We run the app on port 5000
    app.run(host="0.0.0.0", port=5000)
