FROM python:3.11-slim

# Install LibreOffice and dependencies (no unoconv from apt)
RUN apt-get update && apt-get install -y \
    libreoffice \
    python3-uno \
    curl \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .

# Install Python dependencies + unoconv from PyPI
RUN pip install --no-cache-dir -r requirements.txt unoconv

COPY . .

RUN mkdir -p /converted_files

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
