FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Install uv globally
RUN pip install uv

# Copy project definition files to the working directory
COPY pyproject.toml uv.lock ./

# Install dependencies using uv
RUN uv sync --no-cache

# Copy the rest of the application code
COPY . .

# Expose the application port
EXPOSE 8881

# Command to run the application
CMD ["uv", "run", "--host=0.0.0.0", "--port=8881", "main:app"]

