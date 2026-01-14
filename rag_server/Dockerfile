FROM python:3.11-slim

# Keep Python from writing .pyc files and enable stdout/stderr logging
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install minimal system dependencies needed for common Python packages.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       gcc \
       build-essential \
       libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first for better layer caching
COPY requirements.txt /app/requirements.txt

# Install python deps (fall back to a small default set if requirements.txt is empty)
RUN pip install --upgrade pip setuptools wheel \
    && if [ -s /app/requirements.txt ]; then \
         pip install -r /app/requirements.txt; \
       else \
         pip install fastapi "uvicorn[standard]" requests; \
       fi

# Create a non-root users and make /app owned by that users
RUN useradd --create-home appuser || true

# Copy app source and set ownership
COPY . /app
RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

# Default command: runs uvicorn assuming app is defined in `main.py` as `app`
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

