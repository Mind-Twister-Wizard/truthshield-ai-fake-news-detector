# RapidAPI Setup

TruthShield AI uses RapidAPI Real-Time News Data for live web/news verification.

## Required variables

Use these names exactly:

```text
RAPIDAPI_KEY
RAPIDAPI_HOST
```

Recommended host:

```text
real-time-news-data.p.rapidapi.com
```

## Important security rule

Never commit your API key to GitHub.

Correct places for the key:

- Hugging Face Spaces secrets
- Render environment variables
- Local `.env` file ignored by Git

Wrong places for the key:

- `app.py`
- `README.md`
- `web_verifier.py`
- public screenshots

## Common errors

| Error | Meaning |
|---|---|
| 401 Unauthorized | Key missing or invalid |
| 403 Forbidden | Key not subscribed, wrong app, wrong endpoint, or plan issue |
| 429 Too Many Requests | API quota or rate limit reached |
| Sources Checked = 0 | API returned no usable matching news results |
