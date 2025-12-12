# Use an official Python runtime as a parent image
FROM python:3.11-slim-buster

# Set the working directory in the container to /app
WORKDIR /app

# Set environment variables
# PYTHONUNBUFFERED: Ensures that Python output is sent straight to the terminal
#                   without being buffered, which is good for real-time logging in Docker.
ENV PYTHONUNBUFFERED 1

# Copy the requirements file into the container at /app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the current directory contents into the container at /app
COPY . .

# Expose port 8000 to the host machine
EXPOSE 8000

# Run the Django development server when the container launches
# This command is overridden by the 'command' in docker-compose.yml,
# but it's good practice to have a default here.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
