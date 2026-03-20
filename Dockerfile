FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Install uv globally
RUN pip install uv

# Copy project definition files to the working directory
COPY pyproject.toml uv.lock ./

# Install dependencies using uv
RUN uv sync --no-cache --no-dev --frozen

# Copy the rest of the application code
COPY . .

# Expose the application port
EXPOSE 8000

# Command to run the application
CMD ["uv", "run", "-m", "gunicorn", "-k", "uvicorn.workers.UvicornWorker", "-b", "0.0.0.0:8000", "src.main:app"]

# CMD ["uv", "run", "-m", "gunicorn", "src.main:app", "--host=0.0.0.0", "--port=8000"]
