# HCN BizPilot

An agentic AI consulting assistant for rural Indiana small businesses,
built for Heartland Community Network.

## What it does

A business owner fills out a short intake form.
Four Claude AI agents run in **parallel**:

| Agent | Role |
|-------|------|
| 🔍 **Market Analyst** | Researches competitors and local trends using web search |
| 💻 **Digital Auditor** | Scores their online presence and gives quick wins |
| 🗺️ **Strategy Advisor** | Generates a tailored 90-day action plan |
| 🤝 **HCN Matchmaker** | Recommends specific HCN services for their situation |

A **synthesis agent** combines all outputs into a branded PDF report emailed to the business owner and HCN staff — in under 2 minutes.

## Impact

Reduces consulting report generation from ~4 hours to ~2 minutes.

## Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11 + FastAPI |
| AI | Anthropic Claude (claude-sonnet-4-6) |
| Frontend | React + Vite |
| PDF | WeasyPrint |
| Email | SMTP via smtplib (Gmail) |
| Deploy | Docker Compose on DigitalOcean |

## Quick Start (Local)

```bash
# 1. Clone the repo
git clone https://github.com/koushik717/hcn-bizpilot.git
cd hcn-bizpilot

# 2. Set up environment
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY, SMTP_USER, SMTP_PASS

# 3. Run with Docker Compose
docker compose up --build

# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# API docs: http://localhost:8000/docs
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | Your Anthropic API key |
| `SMTP_USER` | Gmail address for sending reports |
| `SMTP_PASS` | Gmail App Password (not your account password) |
| `HCN_EMAIL` | HCN staff email to CC on every report |

### Gmail App Password Setup
1. Go to [myaccount.google.com](https://myaccount.google.com)
2. Security → 2-Step Verification → App passwords
3. Create app password for "Mail"
4. Use the 16-character password as `SMTP_PASS`

## Deploy to DigitalOcean

```bash
ssh root@157.230.83.134
git clone https://github.com/koushik717/hcn-bizpilot.git
cd hcn-bizpilot
cp .env.example .env && nano .env
docker compose up -d --build
docker compose logs -f backend
```

## Built by

Koushik Nakka — for Heartland Community Network, Bloomington IN
