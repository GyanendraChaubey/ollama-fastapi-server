# Ollama FastAPI Endpoint

A production-ready FastAPI wrapper for a local Ollama instance. This project creates a secure, accessible REST API endpoint to interact with local language models, effectively acting as a private, self-hosted ChatGPT server for your team or applications.

## Features

- **FastAPI Framework**: High performance, easy-to-use API framework.
- **API Key Protection**: Secures the endpoint so only authorized users/applications can access it.
- **Production-Ready Structure**: Clean architecture separating configuration, authentication, and routing.
- **Docker Support**: Ready for easy deployment to any Linux/GPU server.
- **Gunicorn Integration**: Configured for robust background execution in production environments.

## Prerequisites

- Python 3.11+
- [uv](https://github.com/astral-sh/uv) (recommended) or `pip` for dependency management.
- A local instance of [Ollama](https://ollama.ai/) running and accessible.

## Project Structure

```text
ollama-endpoint/
├── config.py         # Handles environment variables (API_KEY, OLLAMA_URL)
├── auth.py           # Contains the API key dependency validation logic
├── server.py         # Main FastAPI application and routing
├── requirements.txt  # Project dependencies
└── Dockerfile        # Production container configuration
```

## Installation

1. **Clone or navigate to the repository:**
   ```bash
   cd ollama-endpoint
   ```

2. **Create a virtual environment and install dependencies:**
   Using `uv` (recommended):
   ```bash
   uv venv
   source .venv/bin/activate
   uv pip install -r requirements.txt
   ```
   Or using standard `pip`:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

## Configuration

You can customize the server behavior using environment variables. If not set, the following defaults are used:

| Variable | Default Value | Description |
| :--- | :--- | :--- |
| `API_KEY` | `mysecretkey` | The secret key required to access the `/chat` endpoint. |
| `OLLAMA_URL` | `http://localhost:11434/api/generate` | The URL of your local Ollama instance. |
| `MODEL_NAME` | `alibayram/medgemma:4b` | The specific Ollama model to invoke. |

*To change these, simply export them in your terminal before running the server or define them in a `.env` file (requires python-dotenv).*

## Running the Server

### Development Mode

Run the server with hot-reloading for development:

```bash
uvicorn server:app --reload --port 8000
```
*(If using `uv`, prefix with `uv run`)*

### Production Mode (Local)

Run the server in the background using Gunicorn with 4 worker processes:

```bash
gunicorn -w 4 -k uvicorn.workers.UvicornWorker server:app --bind 0.0.0.0:8000
```

## Usage

Once the server is running, you can interact with the `/chat` endpoint. You must include the `x-api-key` header for authentication.

**Example Request using `curl`:**

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -H "x-api-key: mysecretkey" \
  -d '{"prompt": "Explain diabetes in simple terms."}'
```

**Example Response:**

```json
{
  "response": "Diabetes is a chronic (long-lasting) health condition that affects how your body turns food into energy..."
}
```

## Docker Deployment

To deploy this API using Docker, making it easy to migrate and test locally before moving to a production Linux GPU server:

1. **Build the image (Same for Local/Production):**
   ```bash
   docker build -t ollama-fastapi .
   ```

2. **Run the container (Local Mac with OrbStack/Docker Desktop):**
   Because the Docker container needs to reach your host machine's Ollama instance, you need to use a special Docker DNS hostname instead of `localhost`.
   
   If using **OrbStack**:
   ```bash
   docker run -d -p 8000:8000 --name ollama-api \
     -e API_KEY="your_secure_api_key" \
     -e OLLAMA_URL="http://host.orb.internal:11434/api/generate" \
     ollama-fastapi
   ```

   If using **Docker Desktop**:
   ```bash
   docker run -d -p 8000:8000 --name ollama-api \
     -e API_KEY="your_secure_api_key" \
     -e OLLAMA_URL="http://host.docker.internal:11434/api/generate" \
     ollama-fastapi
   ```

3. **Run the container (Production Linux/GPU Server):**
   When deploying on a Linux machine where Ollama is running natively on the same server network, you can usually point the URL directly to the server's localhost or internal network IP.
   ```bash
   docker run -d --network="host" --name ollama-api \
     -e API_KEY="your_secure_api_key" \
     -e OLLAMA_URL="http://127.0.0.1:11434/api/generate" \
     ollama-fastapi
   ```

4. **Stop the container:**
   To stop the running container:
   ```bash
   docker stop ollama-api
   ```
   To remove it completely (so you can rebuild or spin up a new one):
   ```bash
   docker rm ollama-api
   ```
