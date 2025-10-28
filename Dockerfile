# Use a well-maintained, official base image from the Jupyter Docker Stacks project.
# This image includes Python 3.11, a pre-configured Jupyter environment, and a non-root user 'jovyan' for better security.
FROM jupyter/base-notebook:python-3.11

# The base image creates a non-root user 'jovyan' (UID=1000) by default.
# We will install our packages as this user to avoid permission issues.
USER jovyan

# Install the required Python packages.
# We use pip to install dspy-ai and its optional dependencies for Ollama.
# Pinning the version ensures that the tutorial remains reproducible in the future.
# --no-cache-dir is a good practice in Docker to keep image sizes smaller.
RUN pip install --no-cache-dir \
    "dspy-ai[ollama]==2.4.10" \
    jupyterlab

# The base image already configures the container to start Jupyter Lab on port 8888.
# No further CMD or ENTRYPOINT is needed.
