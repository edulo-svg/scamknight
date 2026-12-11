import os
import re
import requests
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import openai

# 🔑 Keys are loaded from .env (never commit real keys) — see .env.example
load_dotenv()
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
VIRUSTOTAL_API_KEY = os.environ["VIRUSTOTAL_API_KEY"]

openai.api_key = OPENAI_API_KEY

# 🔍 найти ссылки
def extract_urls(text):
    return re.findall(r"(https?://[^\s]+)", text)

# 🔍 проверить ссылку
def check_url(url):
    headers = {"x-apikey": VIRUSTOTAL_API_KEY}
    response = requests.post(
        "https://www.virustotal.com/api/v3/urls",
        headers=headers,
        data={"url": url}
    )

    if response.status_code != 200:
        return "⚠️ Error checking"

    url_id = response.json()["data"]["id"]

    report = requests.get(
        f"https://www.virustotal.com/api/v3/analyses/{url_id}",
        headers=headers
    )

    stats = report.json()["data"]["attributes"]["stats"]

    if stats["malicious"] > 0:
        return "🚨 Malicious"
    elif stats["suspicious"] > 0:
        return "⚠️ Suspicious"
    else:
        return "✅ Safe"

# 🤖 AI анализ
async def analyze(text):
    prompt = f"""
You are a scam detection AI.

Classify:
SCAM / SUSPICIOUS / SAFE

Explain simply and clearly.

Message:
{text}
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

# 📩 обработка
async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    reply = "🤖 Scam Detector:\n\n"

    ai = await analyze(text)
    reply += ai + "\n\n"

    urls = extract_urls(text)
    if urls:
        reply += "🔗 Links:\n"
        for u in urls:
            reply += f"{u} → {check_url(u)}\n"

    await update.message.reply_text(reply)

# ▶️ запуск
app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, handle))

print("Bot running...")
app.run_polling()