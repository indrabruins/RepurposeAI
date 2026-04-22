# RepurposeAI - Content Repurposing Platform

## What is RepurposeAI?

Turn one piece of content into multiple formats for all platforms.

**One video → 10+ posts**

## Features

### Supported Formats
- Tweets (5-pack)
- LinkedIn posts
- Newsletters
- Video scripts
- Instagram captions
- Facebook posts
- TikTok ideas
- YouTube descriptions
- Podcast notes
- Email sequences
- Twitter threads

### API

```python
import requests

# Repurpose content
response = requests.post("http://localhost:8000/api/repurpose", json={
    "content": "Your blog post, video, or content here...",
    "formats": ["tweets", "linkedin", "newsletter"],
    "user_id": "user123"
})

print(response.json())
```

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API info |
| GET | /health | Health check |
| POST | /api/repurpose | Repurpose content |
| GET | /api/history/{user_id} | Get history |
| GET | /api/analytics/{user_id} | Usage analytics |

## Pricing

| Plan | Price | Features |
|------|-------|----------|
| Free | $0 | 10 repurposes/month |
| Pro | $29/mo | Unlimited, all formats |
| Team | $99/mo | 5 seats, API |

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
# Add OPENAI_API_KEY to .env
python3 api.py
```

## Deployment

See `DEPLOY.md` for detailed deployment instructions.

## Files

- `api.py` - Main API
- `landing.html` - Marketing page
- `requirements.txt` - Dependencies

---

*Version 2.0 - March 2026*
