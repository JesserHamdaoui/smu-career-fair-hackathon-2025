FROM condaforge/miniforge3

# Copy environment file
COPY environment.yml /tmp/environment.yml

# Create environment
RUN conda env create -f /tmp/environment.yml && conda clean -a -y

# Activate conda env for all next commands
SHELL ["conda", "run", "-n", "n8n-env", "/bin/bash", "-c"]

# Install n8n globally
RUN npm install -g n8n

WORKDIR /app

COPY app /app

EXPOSE 5678 8003

CMD ["conda", "run", "--no-capture-output", "-n", "n8n-env", \
     "python", "main.py"]
