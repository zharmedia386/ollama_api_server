# Ollama Server API

A FastAPI-based server that provides a REST API interface for Ollama's local LLM models, specifically configured for Llama 3.1. This project allows you to interact with your local Ollama models through HTTP requests with support for both streaming and non-streaming responses.

## Features

- 🚀 **FastAPI-based REST API** for Ollama models
- 🔄 **Streaming support** with Server-Sent Events (SSE)
- 📝 **Non-streaming responses** for complete text generation
- 🔧 **Simple configuration** with no authentication required
- 🐍 **Python-based** with easy setup and deployment

## Prerequisites

- Python 3.7+
- Ollama installed and running locally
- Llama 3.1 model downloaded

## Installation

### 1. Clone or download this project

### 2. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 3. Ensure Ollama is running with Llama 3.1
```bash
# Check if Ollama is installed
ollama --version

# Check available models
ollama list

# If llama3.1 is not installed, pull it
ollama pull llama3.1
```

## Usage

### Starting the Server

```bash
# Development mode (with auto-reload)
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn main:app --host 0.0.0.0 --port 8000
```

The server will be available at `http://localhost:8000`

### API Documentation

Once the server is running, you can access:
- **Interactive API docs**: http://localhost:8000/docs
- **Alternative docs**: http://localhost:8000/redoc

## API Endpoints

### POST `/generate`

Generate text using the Llama 3.1 model.

#### Request Body

```json
{
  "prompt": "Tell me about Python programming",
  "is_streaming": false
}
```

#### Parameters

- `prompt` (string, required): The input text to send to the model
- `is_streaming` (boolean, optional): Whether to stream the response. Defaults to `false`

#### Response Format

**Non-streaming mode** (`is_streaming: false`):
```json
{
  "response": "Python is a high-level, interpreted programming language..."
}
```

**Streaming mode** (`is_streaming: true`):
Returns Server-Sent Events (SSE) format:
```
data: {"response": "Python"}
data: {"response": " is"}
data: {"response": " a"}
...
```

## Testing

### Using the provided test script

```bash
python test-api.py
```

This will test both streaming and non-streaming modes.

### Using curl

**Non-streaming request:**
```bash
curl -X POST "http://localhost:8000/generate" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Hello, how are you?", "is_streaming": false}'
```

**Streaming request:**
```bash
curl -X POST "http://localhost:8000/generate" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Hello, how are you?", "is_streaming": true}'
```

### Using Python requests

```python
import requests
import json

# Non-streaming
response = requests.post(
    "http://localhost:8000/generate",
    json={"prompt": "Tell me about AI", "is_streaming": False}
)
print(response.json())

# Streaming
response = requests.post(
    "http://localhost:8000/generate",
    json={"prompt": "Tell me about AI", "is_streaming": True},
    stream=True
)
for line in response.iter_lines():
    if line:
        line_str = line.decode('utf-8')
        if line_str.startswith('data: '):
            data = json.loads(line_str[6:])
            print(data['response'], end='', flush=True)
```

## Project Structure

```
31-07-25-ollama-server/
├── main.py              # FastAPI server implementation
├── test-api.py          # Test script for the API
├── requirements.txt     # Python dependencies
└── README.md           # This documentation
```

## Deployment on VPS

### 1. Install Ollama on your VPS

**Ubuntu/Debian:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Other systems:** Check https://ollama.ai/download

### 2. Pull the model
```bash
ollama pull llama3.1
```

### 3. Start Ollama service
```bash
# Start Ollama
ollama serve

# Or run in background
nohup ollama serve &
```

### 4. Deploy your FastAPI app
```bash
# Install dependencies
pip install fastapi uvicorn ollama

# Run your app
uvicorn main:app --host 0.0.0.0 --port 8000
```

### VPS Requirements

- **Storage**: At least 6-8GB free space (4.9GB for model + system)
- **RAM**: 4-8GB RAM for optimal performance
- **CPU**: Multi-core recommended for better performance

### Production Considerations

1. **Process Management**: Use `systemd` or `supervisor` for auto-restart
2. **Reverse Proxy**: Set up nginx for SSL termination and load balancing
3. **Environment Variables**: Configure ports and other settings via env vars
4. **Logging**: Implement proper logging for monitoring
5. **Security**: Consider adding authentication for production use

## Alternative Models

If 4.9GB is too large for your VPS, consider smaller models:

```bash
# Smaller alternatives
ollama pull llama3.1:1b    # ~1GB
ollama pull llama3.1:3b    # ~2GB
ollama pull mistral:7b     # ~4GB
```

To use a different model, update the model name in `main.py`:
```python
response = ollama.chat(model="your-model-name", messages=[...])
```

## Troubleshooting

### Common Issues

1. **"Model not found" error**: Make sure you've pulled the model with `ollama pull llama3.1`
2. **Ollama not running**: Start Ollama with `ollama serve`
3. **Port already in use**: Change the port in the uvicorn command
4. **Memory issues**: Consider using a smaller model or increasing VPS RAM

### Checking Ollama Status

```bash
# Check if Ollama is running
ps aux | grep ollama

# Check available models
ollama list

# Test Ollama directly
ollama run llama3.1 "Hello, world!"
```

## Development

### Adding New Features

1. **New endpoints**: Add new route functions in `main.py`
2. **Different models**: Modify the model parameter in the `ollama.chat()` calls
3. **Authentication**: Add middleware for API key validation
4. **Rate limiting**: Implement request rate limiting

### Code Structure

The main components are:
- `GenerateRequest`: Pydantic model for request validation
- `generate()`: Main endpoint handler with streaming/non-streaming logic
- `StreamingResponse`: FastAPI response type for streaming data

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues and enhancement requests!