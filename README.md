# dspy_ollama

## Building and Optimizing a Tool-Using AI Agent with DSPy and Ollama

This project provides a complete, self-contained workshop for learning how to build and optimize a tool-using AI agent using the DSPy framework. The entire environment, including a local Large Language Model (LLM) served by Ollama and a Jupyter Lab development environment, is containerized with Docker for a seamless, single-command setup.

You will journey from a basic "hello world" connection to a fully optimized, programmatic AI pipeline, moving beyond manual prompt engineering to a more robust, software-driven approach.

## Prerequisites

You only need one thing installed on your system:

```bash
Docker and Docker Compose
```

That's it! All other dependencies are handled within the containerized environment.

## Getting Started

Follow these steps to launch the environment and begin the tutorial.

1. Launch the Environment
Open your terminal, navigate to the project directory, and run the following command. This will build the Jupyter environment, download the Ollama server image, and start both services in the background.

```Bash
docker compose up --build -d
```

2. Pull the LLM
The Ollama server is now running, but it doesn't have any models yet. We need to execute a command inside the ollama container to download the llama3 model.

```Bash
docker compose exec ollama ollama run llama3
```

You will see a download progress bar. This may take a few minutes depending on your internet connection. Once it's complete, the model will be permanently stored in a Docker volume, so you only need to do this once.

3. Access Jupyter Lab
Your development environment is now ready.

Open your web browser and navigate to: http://localhost:8888

Enter the password: When prompted for a password or token, enter the following: dspy-workshop

This static token is configured in the docker-compose.yml file for your convenience, so you don't have to look it up in the container logs every time you start the environment.

## Tutorial Structure
Once inside Jupyter Lab, you will see a src directory in the file browser on the left. This contains the four tutorial scripts. Open them in order to follow the learning path:

1. 01_setup_and_connection.py: A quick-start script to confirm that DSPy can successfully connect to the llama3 model running in the Ollama container.

2. 02_core_concepts.py: Introduces the fundamental building blocks of DSPy—Signatures and Modules—and demonstrates a baseline failure to motivate the need for more advanced techniques.

3. 03_building_an_agent.py: Solves the problem from the previous script by implementing a ReAct agent that can reason and use a simple Calculator tool.

4. 04_optimization.py: Introduces the concept of DSPy Optimizers. You'll use BootstrapFewShot to automatically generate a high-quality, few-shot prompt for your agent, "compiling" it into a more robust and reliable program.

## Project Structure
The project is organized as follows:

```bash
dspy-ollama-workshop/
├── docker-compose.yml
├── Dockerfile
├── README.md
└── src/
    ├── 01_setup_and_connection.py
    ├── 02_core_concepts.py
    ├── 03_building_an_agent.py
    └── 04_optimization.py
```

## Shutting Down
When you are finished with the workshop, you can stop and remove the containers with a single command:

```Bash
docker compose down
```

If you also want to remove the Docker volume containing the downloaded llama3 model, use the -v flag:

```Bash
docker compose down -v
```