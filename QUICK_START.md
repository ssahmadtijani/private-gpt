# Quick Start Guide

## Prerequisites Checklist

- [ ] PostgreSQL installed with pgvector extension
- [ ] Ollama installed and running
- [ ] Python 3.11 installed
- [ ] Poetry installed

## Setup Commands (Run Once)

```powershell
# 1. Navigate to project
cd C:\Users\ultra\source\repos\private-gpt\private-gpt

# 2. Install dependencies
poetry install

# 3. Pull Ollama models
ollama pull llama3.1
ollama pull nomic-embed-text

# 4. Start Ollama server (in separate terminal)
ollama serve
```

## Run the API

```powershell
# Navigate to project
cd C:\Users\ultra\source\repos\private-gpt\private-gpt

# Start the API
poetry run python -m private_gpt
```

## Test the API

### Open API Documentation
Open your browser to: **http://localhost:8001/docs**

### Test Health Endpoint
```powershell
curl http://localhost:8001/v1/health
```

### Upload a Test Document
```powershell
curl -X POST "http://localhost:8001/v1/ingest/file" -F "file=@C:\path\to\your\document.pdf"
```

### Ask a Question
```powershell
curl -X POST "http://localhost:8001/v1/chat/completions" `
  -H "Content-Type: application/json" `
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

## Configuration

Edit `settings.yaml` if you need to change:
- Database credentials
- Ollama models
- Server port
- CORS settings

## Troubleshooting

### "Connection refused" error
- Make sure Ollama is running: `ollama serve`
- Check PostgreSQL is running: `pg_isready`

### "Model not found" error
- Pull the models: `ollama pull llama3.1` and `ollama pull nomic-embed-text`

### "Database connection error"
- Verify PostgreSQL credentials in `settings.yaml`
- Ensure pgvector extension is installed: `CREATE EXTENSION vector;`

## For Your Presentation

1. **Start Ollama**: `ollama serve` (in background)
2. **Start API**: `poetry run python -m private_gpt`
3. **Open Browser**: http://localhost:8001/docs
4. **Demo**: Upload a document and ask questions

## API Endpoints for Blazor Integration

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/v1/health` | GET | Health check |
| `/v1/ingest/file` | POST | Upload document |
| `/v1/ingest/list` | GET | List documents |
| `/v1/ingest/{doc_id}` | DELETE | Delete document |
| `/v1/chat/completions` | POST | Ask questions |
| `/v1/chunks` | POST | Search documents |

## Stop the API

Press `Ctrl+C` in the terminal where the API is running.
