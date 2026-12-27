# LaunchLocal AI Agency

AI-powered marketing agency system for local businesses (built for Launch Local 661, Bakersfield CA).

## Features

- **Lead Generator**: Sample generator + CSV import (ready for Google Maps, Apollo, etc.)
- **Auto Cold Outreach**: Multi-step Email + SMS sequences with AI responder
- **AI Asset Previews**: Instant website HTML mockups, Google/Facebook ad copy, local SEO reports
- **Paid Customer Autopilot**:
  - Build & deploy websites (Vercel-ready)
  - Setup Google Ads & Facebook Ads
  - Local SEO optimization (GBP, citations, content, reviews)

## Quick Start

```bash
git clone https://github.com/JimmyWalkins/launchlocal-ai-agency.git
cd launchlocal-ai-agency
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys (Twilio, SendGrid, etc.)

# Run the full pipeline demo
python orchestrator.py

# Launch the agency dashboard
streamlit run dashboard.py
```

## Architecture

```
orchestrator.py          # Main pipeline runner
dashboard.py             # Streamlit agency UI
database.py              # SQLite models
agents/
  lead_generator.py
  outreach_agent.py      # Email/SMS + AI responder
  ai_preview_agent.py    # Asset previews
  website_agent.py
  ads_agent.py
  seo_agent.py
```

## Production Integration Points

1. **Email**: Uncomment SendGrid/SMTP in `agents/outreach_agent.py`
2. **SMS**: Uncomment Twilio in same file + set up inbound webhook for AI responder
3. **AI**: Plug in OpenAI/Groq/Claude/Grok for smarter responder and content generation
4. **Website Deploy**: Use Vercel API or CLI in `agents/website_agent.py`
5. **Ads**: Implement Google Ads and Facebook Business SDK
6. **SEO**: Connect Google Business Profile API or tools like BrightLocal

Built for Launch Local 661 • Bakersfield, CA
