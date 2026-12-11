# Scam-Check Telegram Bot

A Telegram bot that helps people spot scam messages. Forward or paste a message and it replies with:

- an **AI verdict** (SCAM / SUSPICIOUS / SAFE) with a short, plain explanation (OpenAI `gpt-4o-mini`);
- a **safety check for every link** in the message, using the VirusTotal URL scanning API.

This was the first prototype of my capstone project, **ScamKnight** — an explainable scam-message risk scorer: [scamknight-capstone](https://github.com/edulo-svg/scamknight-capstone).

## Tech
Python · python-telegram-bot · OpenAI API · VirusTotal API · python-dotenv

## Run it
```bash
pip install -r requirements.txt
cp .env.example .env   # then add your own keys
python bot.py
```

API keys are read from `.env`, which is git-ignored, so they never end up in the repo.
