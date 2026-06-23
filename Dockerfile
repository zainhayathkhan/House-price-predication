# Use an official lightweight Python image
FROM python:3.10-slim

# Set workdir
WORKDIR /app

# Keep Python from writing .pyc files to disc
ENV PYTHONDONTWRITEBYTECODE 1
# Buffer stdout/stderr
ENV PYTHONUNBUFFERED 1

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy app
COPY . /app/

# Expose port (the platform should set $PORT for production)
EXPOSE 5000

# Start the app
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:5000"]
