# Base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY model.pkl /app/
COPY inference.py /app/
COPY requirements.txt /app/

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create input/output directories inside container
RUN mkdir -p /input/logs /output

# Default command
CMD ["python", "inference.py"]
