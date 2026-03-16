# RepurposeAI - Deploy Guide

## Quick Start

```bash
cd ~/work/ai-content-repurpose

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env and add your OpenAI API key

# Run the API
python api.py
```

The API will start at `http://localhost:8000`

## API Endpoints

- `GET /` - API info
- `GET /health` - Health check
- `POST /api/repurpose` - Repurpose content
- `GET /api/history/{user_id}` - Get user history

## Example Usage

```python
import requests

response = requests.post("http://localhost:8000/api/repurpose", json={
    "content": "Your blog post content here...",
    "formats": ["tweets", "linkedin", "newsletter"],
    "user_id": "user123"
})

print(response.json())
```

## Deployment

### Render / Railway / Heroku
1. Push to GitHub
2. Connect to platform
3. Set environment variable: `OPENAI_API_KEY`
4. Build command: `pip install -r requirements.txt`
5. Run command: `python api.py`

### Docker
```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "api.py"]
```
