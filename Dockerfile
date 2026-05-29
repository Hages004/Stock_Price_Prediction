# Start with Python
FROM python:3.12

# Set working directory inside container
WORKDIR /app

# Copy requirements first
COPY requirements.txt .

# Install all libraries
RUN pip install -r requirements.txt

# Copy your project files
COPY main.py .
COPY stock_model.pkl .

# Run the API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]