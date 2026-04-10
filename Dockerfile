FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy requirements first to utilize Docker caching
COPY requirements.txt .

# Install all dependencies
# We include the ones from your requirements.txt AND the missing exporter
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Default command to run your main app
CMD ["python", "app.py"]