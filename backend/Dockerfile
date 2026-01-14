FROM python:3.11-slim

# Keep Python from writing .pyc files and enable stdout/stderr logging
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install small set of system dependencies required for some Python packages.
# We keep the list minimal to keep the image small. If your project needs
# additional system libraries (mupdf, tesseract, etc.), add them here.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       gcc \
       build-essential \
       libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first for better layer caching
COPY requirements.txt /app/requirements.txt

# Upgrade pip and install dependencies. If requirements.txt is empty or missing,
# fall back to installing a small, sensible default set required by `main.py`.
RUN pip install --upgrade pip setuptools wheel \
    && if [ -s /app/requirements.txt ]; then \
         pip install -r /app/requirements.txt; \
       else \
         pip install fastapi "uvicorn[standard]" pymupdf pymupdf4llm requests pydantic; \
       fi

# Copy application code
COPY . /app

EXPOSE 8000

# Default command to run the FastAPI app with uvicorn. The Dockerfile lives in
# the `backend/` directory, and `main.py` defines `app` at top-level, so
# `uvicorn main:app` is correct when the build context is the backend folder.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

