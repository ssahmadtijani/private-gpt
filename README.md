# Document Q&A API

A streamlined REST API for document ingestion and intelligent question answering using Ollama and PostgreSQL.

## Overview

This API provides a production-ready solution for building context-aware AI applications. It handles document ingestion, vectorization, and retrieval-augmented generation (RAG) to answer questions based on your uploaded documents.

## Features

- **Document Ingestion**: Upload and process documents in various formats
- **Context-Aware Q&A**: Ask questions and get answers based on your documents
- **Vector Search**: Efficient semantic search using PostgreSQL with pgvector
- **Ollama Integration**: Local LLM inference using Ollama
- **Streaming Support**: Real-time streaming responses
- **OpenAPI Compatible**: REST API following OpenAI's API standards

## Prerequisites

- Python 3.11+
- PostgreSQL with pgvector extension
- Ollama running locally

## Quick Start

### 1. Install PostgreSQL with pgvector

Ensure PostgreSQL is installed and the pgvector extension is enabled:

```sql
CREATE EXTENSION vector;
```

### 2. Install Ollama

Download and install Ollama from [ollama.ai](https://ollama.ai), then pull the required models:

```bash
ollama pull llama3.1
ollama pull nomic-embed-text
```

### 3. Install Dependencies

```bash
poetry install
```

Or using pip:

```bash
pip install -r requirements.txt
```

### 4. Configure Settings

Edit `settings.yaml` with your database credentials and preferences:

```yaml
postgres:
  host: localhost
  port: 5432
  database: postgres
  user: your_user
  password: your_password
  schema_name: private_gpt

ollama:
  llm_model: llama3.1
  embedding_model: nomic-embed-text
  api_base: http://localhost:11434
```

### 5. Start the API

```bash
poetry run python -m private_gpt
```

The API will be available at `http://localhost:8001`

## API Endpoints

### Document Ingestion

**Upload a file:**
```bash
POST /v1/ingest/file
Content-Type: multipart/form-data

file: <your-document>
```

**Ingest text:**
```bash
POST /v1/ingest/text
{
  "file_name": "document.txt",
  "text": "Your text content here"
}
```

**List ingested documents:**
```bash
GET /v1/ingest/list
```

**Delete a document:**
```bash
DELETE /v1/ingest/{doc_id}
```

### Chat Completions

**Ask questions about your documents:**
```bash
POST /v1/chat/completions
{
  "messages": [
    {
      "role": "user",
      "content": "What is the main topic of the documents?"
    }
  ],
  "use_context": true,
  "include_sources": true,
  "stream": false
}
```

### Retrieve Relevant Chunks

**Search for relevant document chunks:**
```bash
POST /v1/chunks
{
  "text": "search query",
  "limit": 10
}
```

### Health Check

```bash
GET /v1/health
```

## Configuration

The application uses `settings.yaml` for configuration. Key settings include:

- **server**: Port, CORS settings
- **llm**: LLM mode and parameters
- **embedding**: Embedding model configuration
- **ollama**: Ollama-specific settings
- **postgres**: Database connection details
- **vectorstore**: Vector storage configuration

## Integration with Blazor Frontend

This API is designed to integrate seamlessly with Blazor frontends. Example C# code:

```csharp
var client = new HttpClient { BaseAddress = new Uri("http://localhost:8001") };

// Upload a document
var content = new MultipartFormDataContent();
content.Add(new StreamContent(fileStream), "file", fileName);
var response = await client.PostAsync("/v1/ingest/file", content);

// Ask a question
var chatRequest = new
{
    messages = new[] { new { role = "user", content = "Your question?" } },
    use_context = true,
    include_sources = true
};
var json = JsonSerializer.Serialize(chatRequest);
var chatResponse = await client.PostAsync("/v1/chat/completions", 
    new StringContent(json, Encoding.UTF8, "application/json"));
```

## Architecture

- **FastAPI**: High-performance web framework
- **LlamaIndex**: RAG pipeline implementation
- **PostgreSQL + pgvector**: Vector storage and retrieval
- **Ollama**: Local LLM inference
- **Dependency Injection**: Clean, modular architecture

## Development

### Project Structure

```
private_gpt/
├── components/       # Core components (LLM, embeddings, vector store)
├── server/          # API routers and services
│   ├── chat/        # Chat completions endpoint
│   ├── chunks/      # Chunk retrieval endpoint
│   ├── completions/ # Text completions endpoint
│   ├── embeddings/  # Embeddings generation endpoint
│   └── ingest/      # Document ingestion endpoint
├── open_ai/         # OpenAI-compatible models
└── settings/        # Configuration management
```

### Running Tests

```bash
poetry run pytest
```

## License

Proprietary - All rights reserved

## Support

For issues or questions, please contact your development team.

  of specific implementations,
  decoupling the actual implementation from its usage.
* Components are placed in
  `private_gpt:components:<component>`. Each *Component* is in charge of providing
  actual implementations to the base abstractions used in the Services - for example
  `LLMComponent` is in charge of providing an actual implementation of an `LLM`
  (for example `LlamaCPP` or `OpenAI`).

## 💡 Contributing
Contributions are welcomed! To ensure code quality we have enabled several format and
typing checks, just run `make check` before committing to make sure your code is ok.
Remember to test your code! You'll find a tests folder with helpers, and you can run
tests using `make test` command.

Don't know what to contribute? Here is the public 
[Project Board](https://github.com/users/imartinez/projects/3) with several ideas. 

Head over to Discord 
#contributors channel and ask for write permissions on that GitHub project.

## 💬 Community
Join the conversation around PrivateGPT on our:
- [Twitter (aka X)](https://twitter.com/PrivateGPT_AI)
- [Discord](https://discord.gg/bK6mRVpErU)

## 📖 Citation
If you use PrivateGPT in a paper, check out the [Citation file](CITATION.cff) for the correct citation.  
You can also use the "Cite this repository" button in this repo to get the citation in different formats.

Here are a couple of examples:

#### BibTeX
```bibtex
@software{Zylon_PrivateGPT_2023,
author = {Zylon by PrivateGPT},
license = {Apache-2.0},
month = may,
title = {{PrivateGPT}},
url = {https://github.com/zylon-ai/private-gpt},
year = {2023}
}
```

#### APA
```
Zylon by PrivateGPT (2023). PrivateGPT [Computer software]. https://github.com/zylon-ai/private-gpt
```

## 🤗 Partners & Supporters
PrivateGPT is actively supported by the teams behind:
* [Qdrant](https://qdrant.tech/), providing the default vector database
* [Fern](https://buildwithfern.com/), providing Documentation and SDKs
* [LlamaIndex](https://www.llamaindex.ai/), providing the base RAG framework and abstractions

This project has been strongly influenced and supported by other amazing projects like 
[LangChain](https://github.com/hwchase17/langchain),
[GPT4All](https://github.com/nomic-ai/gpt4all),
[LlamaCpp](https://github.com/ggerganov/llama.cpp),
[Chroma](https://www.trychroma.com/)
and [SentenceTransformers](https://www.sbert.net/).
