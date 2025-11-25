FROM python:3.11-alpine

WORKDIR /app


RUN apk update \
    && apk add --no-cache \
        build-base \
        tzdata \
        libxml2-dev \
        libxslt-dev \
        gcc \
        musl-dev \
    && rm -rf /var/cache/apk/*

ENV TZ=Asia/Seoul

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "5"]
