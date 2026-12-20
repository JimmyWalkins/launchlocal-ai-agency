# LaunchLocal AI Agency

AI-powered marketing agency system for local businesses.

## Features

- **Lead Generator**: Import or generate leads
- **Auto Cold Outreach**: Email + SMS sequences with AI responder
- **AI Asset Previews**: Instant website mockups, ad creatives, SEO reports for leads
- **Paid Customer Autopilot**:
  - Build & deploy websites
  - Setup Google Ads & Facebook Ads
  - Local SEO optimization (GBP, citations, content)

## Quick Start

```bash
cd launchlocal-ai-agency
python -m venv venv
source venv/bin/activate  # or venv\\Scripts\\activate on Windows
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys

# Initialize and run demo
python orchestrator.py

# Launch dashboard
streamlit run dashboard.py
```

## Production Integration Points

1. **Email**: Uncomment SendGrid/SMTP in `agents/outreach_agent.py`
2. **SMS**: Uncomment Twilio in same file + set up inbound webhook
3. **AI**: Plug in OpenAI/Groq/Claude for smarter responder and content
4. **Website Deploy**: Use Vercel CLI or API in `agents/website_agent.py`
5. **Ads**: Implement Google Ads and Facebook Business SDK
6. **SEO**: Connect Google Business Profile API or third-party tools (Local Falcon, BrightLocal)

## Architecture

```
orchestrator.py          # Main pipeline runner
dashboard.py             # Streamlit agency UI
database.py              # SQLite models
agents/
  lead_generator.py
  outreach_agent.py
  ai_preview_agent.py
  website_agent.py
  ads_agent.py
  seo_agent.py
```

Built for Launch Local 661 • Bakersfield, CA
