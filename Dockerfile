FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Container Apps uses PORT env var; we expose 8080 for convention
EXPOSE 8080


# Use gunicorn for production-ish serving
CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]