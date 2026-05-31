# Use official Python image

FROM python:3.12-slim

# Prevent Python from writing pyc files

ENV PYTHONDONTWRITEBYTECODE=1

# Ensure Python output is sent straight to terminal

ENV PYTHONUNBUFFERED=1

# Set working directory

WORKDIR /app

# Install system dependencies

RUN apt-get update && apt-get install -y 
gcc 
libpq-dev 
build-essential 
&& rm -rf /var/lib/apt/lists/*

# Copy requirements first

COPY requirements.txt .

# Install Python dependencies

RUN pip install --upgrade pip

RUN pip install -r requirements.txt

# Copy project files

COPY . .

# Create media/static directories

RUN mkdir -p media staticfiles

# Collect static files

RUN python manage.py collectstatic --noinput || true

# Expose port

EXPOSE 8000

# Run Gunicorn

CMD ["gunicorn", "generator.wsgi:application", "--bind", "0.0.0.0:8000"]
