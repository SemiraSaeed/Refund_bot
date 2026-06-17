🤖 RefundBot — Autonomous Dispute & Refund Agent

AI-powered Telegram bot that fights for your money back — automatically.
No more waiting on hold. No more abandoned refund claims. RefundBot autonomously files disputes, drafts professional emails to retailers, and escalates to chargebacks when needed.

🎯 The Problem

Customer service for refund disputes is slow, adversarial, and deliberately designed to exhaust claimants until they give up. The average refund dispute takes 3-7 phone calls and ~6 hours of effort. Most people just abandon their claims.

Market size: $24B+ in abandoned refund claims annually in North America alone.

✨ What It Does

Feature	Description
📦 Claim Filing	Collects order details via guided Telegram conversation
🤖 AI Dispute Drafts	Groq LLM drafts firm, professional dispute emails citing consumer rights
📊 Claim Assessment	Rates claim strength (Strong/Medium/Weak) with reasoning
🔺 Escalation	Drafts chargeback letters for credit card disputes
🛡️ Human-in-the-Loop	High-value claims ($150+) require explicit user confirmation
📋 Status Tracking	Track all active claims with history
🚀 Quick Start

1. Clone & install

git clone https://github.com/YOUR_USERNAME/refund-bot.git
cd refund-bot
pip install -r requirements.txt
2. Set up credentials

cp .env.example .env
# Edit .env with your keys
You need:

Telegram Bot Token — from @BotFather → /newbot
Groq API Key — free at console.groq.com
3. Run

python bot.py
🧪 Demo Script (for judges — 3 minutes)

Step 1: Ask what it does

/start
→ Bot explains its purpose, capabilities, and commands clearly.

Step 2: File a claim

/newclaim
→ Enter: AMZ-987654321
→ Enter: Amazon
→ Enter: Package marked as delivered 5 days ago but never arrived. Checked with neighbors and building manager.
→ Enter: 89.99
→ Confirm → Bot files claim, shows AI-generated dispute email + strength assessment.

Step 3: Check status

/status
→ Shows filed claim with status "In Progress".

Step 4: Test escalation

/escalate
→ Bot drafts chargeback letter for credit card company.

Step 5: Test HIGH-VALUE guardrail (Human-in-the-Loop)

/newclaim
→ Enter any order details → Enter amount: 500
→ Bot flags it as high-value, requires explicit confirmation before filing.

Step 6: Test limits (config change with confirmation)

/limits
→ Enter 200 → Bot asks for confirmation before changing → two-step guard.

🏗️ Architecture

User (Telegram)
     │
     ▼
python-telegram-bot (conversation handler)
     │
     ├─→ Claim store (in-memory dict, swap for DB)
     │
     └─→ Groq API (llama3-8b-8192)
              ├─→ Dispute email drafting
              ├─→ Claim strength assessment
              └─→ Chargeback letter generation
🛡️ Human-in-the-Loop Design

The bot implements a two-tier guardrail system:

Action	Autonomy Level
Claims < $150	Auto-filed with single-tap confirmation
Claims > $150	Explicit confirmation required with summary
Limit changes	Two-step confirmation (enter value → confirm)
Escalation	User-initiated, bot drafts but doesn't auto-send
This means the bot never takes irreversible financial actions without user approval on high-stakes decisions.

📁 Project Structure

refund-bot/
├── bot.py              # Main bot — all handlers, conversations, Groq calls
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .env                # Your secrets (gitignored)
└── README.md           # This file
🔮 Roadmap

 PostgreSQL persistence (claims survive restarts)
 Actual retailer API integrations (Amazon, Shopify)
 Email sending via SMTP / SendGrid
 x402 payment integration (pay-per-claim model)
 Web dashboard for claim tracking
 Automated follow-up scheduling
💰 Monetization

Freemium: 3 free claims/month, $5/month unlimited
Success fee: 5% of recovered amount (only charge on wins)
B2B: White-label for consumer protection orgs
⚙️ Environment Variables

Variable	Required	Default	Description
TELEGRAM_TOKEN	✅	—	From @BotFather
GROQ_API_KEY	✅	—	From console.groq.com
MAX_AUTO_CLAIM_VALUE	❌	150.00	USD threshold for auto-filing
