# RepurposeAI - Technical Specification

## Architecture

```
User Input → API → AI (Claude/GPT) → Output Formatter → User
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/repurpose | Repurpose content |
| GET | /api/history/{user_id} | Get user history |

## Tech Stack

- **Backend:** FastAPI + Python
- **AI:** OpenAI GPT-4 / Anthropic Claude
- **Frontend:** HTML/Tailwind/Vanilla JS
- **Database:** PostgreSQL (ready)
- **Deployment:** Vercel/Render

## Costs

| Resource | Cost |
|---------|------|
| API calls | ~$0.01/request |
| Hosting | $0 (Vercel free tier) |
| Domain | $12/year |

## Revenue

| Tier | Price | Margin |
|------|-------|--------|
| Free | $0 | - |
| Creator | $29 | 90%+ |
| Pro | $79 | 95%+ |
