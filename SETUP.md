# Setup Instructions

This guide will help you set up the Document Q&A API on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.11 or higher**
2. **PostgreSQL** with the pgvector extension
3. **Ollama** for local LLM inference
4. **Poetry** (Python dependency manager)

## Step 1: PostgreSQL Setup

### Install PostgreSQL

Download and install PostgreSQL from [postgresql.org](https://www.postgresql.org/download/)

### Enable pgvector Extension

After installing PostgreSQL, enable the pgvector extension:

```sql
-- Connect to your database
psql -U postgres

-- Create the extension
CREATE EXTENSION vector;
```

### Create Database (Optional)

If you want a dedicated database:

```sql
CREATE DATABASE privategpt;
```

## Step 2: Install Ollama

### Download Ollama

Visit [ollama.ai](https://ollama.ai) and download the installer for your platform.

### Pull Required Models

After installing Ollama, pull the models you'll be using:

```bash
ollama pull llama3.1
ollama pull nomic-embed-text
```

### Start Ollama Server

```bash
ollama serve
```

The server will run on `http://localhost:11434` by default.

## Step 3: Install Project Dependencies

### Using Poetry (Recommended)

```bash
# Install dependencies
poetry install

# Activate virtual environment
poetry shell
```

### Using pip

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 4: Configure Settings

Edit the `settings.yaml` file in the project root:

```yaml
server:
  env_name: production
  port: 8001
  cors:
    enabled: true
    allow_origins: ["http://localhost:5000"]  # Your Blazor frontend

llm:
  mode: ollama
  max_new_tokens: 512
  context_window: 3900

embedding:
  mode: ollama
  embed_dim: 768

ollama:
  llm_model: llama3.1
  embedding_model: nomic-embed-text
  api_base: http://localhost:11434

nodestore:
  database: postgres

vectorstore:
  database: postgres

postgres:
  host: localhost
  port: 5432
  database: postgres  # or your database name
  user: postgres      # your PostgreSQL username
  password: your_password  # your PostgreSQL password
  schema_name: private_gpt
```

## Step 5: Run the API

### Start the Server

```bash
# Using Poetry
poetry run python -m private_gpt

# Or if virtual environment is activated
python -m private_gpt
```

The API will start on `http://localhost:8001`

### Verify Installation

Visit `http://localhost:8001/docs` to see the interactive API documentation (Swagger UI).

You can also check the health endpoint:

```bash
curl http://localhost:8001/v1/health
```

## Step 6: Test the API

### Upload a Document

```bash
curl -X POST "http://localhost:8001/v1/ingest/file" \
  -F "file=@/path/to/your/document.pdf"
```

### Ask a Question

```bash
curl -X POST "http://localhost:8001/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "What is this document about?"
      }
    ],
    "use_context": true,
    "include_sources": true,
    "stream": false
  }'
```

## Troubleshooting

### PostgreSQL Connection Issues

- Verify PostgreSQL is running: `pg_isready`
- Check credentials in `settings.yaml`
- Ensure pgvector extension is installed: `SELECT * FROM pg_extension WHERE extname = 'vector';`

### Ollama Issues

- Verify Ollama is running: `curl http://localhost:11434/api/tags`
- Check if models are downloaded: `ollama list`
- Restart Ollama service if needed

### Port Already in Use

If port 8001 is already in use, change it in `settings.yaml`:

```yaml
server:
  port: 8002  # or any other available port
```

## Next Steps

- Integrate with your Blazor frontend
- Customize the LLM model in `settings.yaml`
- Upload your documents and start asking questions!

## Support

For issues or questions, contact your development team.
