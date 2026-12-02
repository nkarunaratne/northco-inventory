# NorthCo Inventory - container image for the Week 4 lab
FROM python:3.12-slim

# Set by the GitHub Actions build: v1 or v2
ARG APP_VERSION=v1
ENV APP_VERSION=${APP_VERSION} \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .

# Run as a non-root user on port 8080
RUN useradd --system --no-create-home northco
USER northco
EXPOSE 8080
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:8080", "app:app"]
