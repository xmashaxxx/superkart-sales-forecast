# Use a minimal base image with Python 3.9 installed
FROM python:3.9-slim

# Set the working directory inside the container to /app
WORKDIR /app

# Copy all files from the current directory on the host to the container's /app directory
COPY . .

# Install Python dependencies without caching to keep the Docker image small
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Expose port 8501 so the container accepts incoming connections on the Streamlit default port
EXPOSE 8501

# Define the command to run the Streamlit app on port 8501 and make it accessible externally
# XSRF protection disabled to allow batch CSV uploads through forwarded URLs
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.enableXsrfProtection=false"]
