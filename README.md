# RepurposeAI 🎯

**One content → 10 formats. 10x your reach.**

AI-powered content repurposing tool. Turn one piece of content into tweets, LinkedIn posts, newsletters, and video scripts in seconds.

---

## Quick Start

### CLI
```bash
cd ~/work/ai-content-repurpose
pip install -r requirements.txt
python content_repurpose.py "Your content here" --formats tweets linkedin
```

### Web (Demo)
```bash
# Open in browser
open index.html
```

### API Server
```bash
python api.py
# API at http://localhost:8000
# Docs at http://localhost:8000/docs
```

---

## Features

| Format | Description |
|--------|-------------|
| 🐦 Tweets | 3-5 engaging tweet hooks |
| 💼 LinkedIn | Professional post with CTA |
| 📧 Newsletter | 2-3 paragraph summary |
| 🎬 Video Script | 60-second video (hook + value + CTA) |

---

## Project Structure

```
ai-content-repurpose/
├── index.html          # Web UI (demo)
├── api.py              # FastAPI backend
├── content_repurpose.py # CLI tool
├── requirements.txt    # Python dependencies
├── MARKETING.md        # Go-to-market strategy
├── README.md           # This file
└── output/             # Generated content
```

---

## Marketing Strategy

See [MARKETING.md](./MARKETING.md) for:
- Target market analysis
- Pricing tiers
- Go-to-market plan
- Content calendar
- Key metrics

---

## Pricing

| Tier | Price | Features |
|------|-------|----------|
| Free | $0 | 5 repurposes/month |
| Creator | $29/mo | Unlimited, all formats |
| Pro | $79/mo | Bulk processing |
| Agency | $199/mo | Team + white-label |

---

## Tech Stack

- **Backend:** FastAPI + Python
- **AI:** OpenAI GPT-4 / Anthropic Claude
- **Frontend:** HTML/CSS/JS (vanilla)
- **Deployment:** Railway / Render / Vercel

---

## Roadmap

- [x] MVP (demo mode)
- [ ] OpenAI integration
- [ ] Direct social posting (Instagram, LinkedIn API)
- [ ] Bulk processing
- [ ] Team features
- [ ] Analytics dashboard

---

## Revenue Potential

| Timeline | Users | MRR |
|----------|-------|-----|
| Month 1 | 50 | $500 |
| Month 3 | 200 | $5K |
| Month 6 | 500 | $25K |
| Year 1 | 2K | $100K |

---

## Contact

Built with 🤖 by OpenClaw + Claude API  
[Your Name] | [Your Email]
