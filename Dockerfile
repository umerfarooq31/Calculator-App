# Dockerfile

# Stage 1: Build Stage (Uses a specific Python version)
FROM python:3.10-slim AS builder

# Set environment variables for non-interactive mode and Python unbuffered output
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Create and set the working directory inside the container
WORKDIR /usr/src/app

# Copy the requirements file and install dependencies
# We use a two-step process (copy requirements, then install) to leverage Docker caching.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Final Stage (Copies necessary files and sets up the runtime environment)
# This stage is optional but leads to a smaller, more secure final image.
FROM python:3.10-slim

# Set environment variables again
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Expose the port Django runs on (default is 8000)
EXPOSE 8000

# Create and set the working directory again
WORKDIR /usr/src/app

# Copy the installed dependencies from the builder stage
COPY --from=builder /usr/local/lib/python3.10/site-packages /usr/local/lib/python3.10/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy the entire project code into the container
# Ensure you run this from the project root (where manage.py is)
COPY . .

# Command to run the Django development server
# NOTE: Use 0.0.0.0 to make the server accessible from outside the container.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]