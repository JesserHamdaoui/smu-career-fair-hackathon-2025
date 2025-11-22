FROM condaforge/miniforge3

# Copy environment file
COPY environment.yml /tmp/environment.yml

# Create environment
RUN conda env create -f /tmp/environment.yml && conda clean -a -y

# Activate conda env for all next commands
SHELL ["conda", "run", "-n", "gateway-env", "/bin/bash", "-c"]

WORKDIR /app

COPY app /app

EXPOSE 8000

CMD ["conda", "run", "--no-capture-output", "-n", "gateway-env", \
     "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
