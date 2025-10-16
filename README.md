# AI Chatbot with Redis Caching

This project is a simple AI-powered chatbot built with FastAPI that uses Redis for caching to improve response times and reduce redundant processing.

## 🎯 Objective

Create an AI-powered chatbot using FastAPI that integrates Redis caching to improve response speed and reduce redundant API calls.

## 🧠 Features

- **FastAPI Endpoint**: A `/chat` endpoint that accepts user queries.
- **Redis Caching**: Caches responses to previously asked questions.
- **Cache Expiration**: Cached entries automatically expire after 10 minutes.
- **Logging**: Logs cache hits and misses to the console for monitoring.
- **Docker Support**: Includes a `Dockerfile` for easy containerization and deployment.

## 🧩 Tech Stack

*   **Backend**: FastAPI
*   **Cache**: Redis
*   **Language**: Python 3.10+

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Redis server running
- Docker (optional, for containerized setup)

### Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd ai-chatbot
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

3.  **Configure environment variables:**
    Create a `.env` file in the root directory and add your Redis configuration (or use the default).
    ```
    REDIS_HOST=localhost
    REDIS_PORT=6379
    CACHE_EXPIRATION_SECONDS=600
    ```

4.  **Run the application:**
    ```bash
    uvicorn app.main:app --reload
    ```
    The application will be available at `http://127.0.0.1:8000`.

## 🧪 Example API Request

Send a `POST` request to `http://127.0.0.1:8000/chat`:

**Request Body:**
```json
{
  "query": "What is FastAPI?"
}
```

**Example Response (Cache Miss):**
```json
{
  "query": "What is FastAPI?",
  "response": "AI response to: What is FastAPI?",
  "cached": false
}
```

**Example Response (Cache Hit):**
```json
{
  "query": "What is FastAPI?",
  "response": "AI response to: What is FastAPI?",
  "cached": true
}
```

## 🐳 Running with Docker

1.  **Build the Docker image:**
    ```bash
    docker build -t ai-chatbot .
    ```

2.  **Run the Docker container:**
    Make sure your Redis server is accessible from the container. If Redis is also in a container, you can use Docker networking. If it's running on your host, you might need to adjust `REDIS_HOST` in your `.env` file (e.g., to `host.docker.internal`).

    ```bash
    docker run -p 8000:8000 --env-file .env ai-chatbot
    ```