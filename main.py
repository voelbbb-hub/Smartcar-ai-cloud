import os
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")
WEBHOOK_PATH = os.getenv("WEBHOOK_PATH")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 SMARTCAR AI CLOUD V1\n\n"
        "Bot berhasil aktif!\n\n"
        "/status - Status server\n"
        "/maju - Maju\n"
        "/mundur - Mundur\n"
        "/kiri - Belok kiri\n"
        "/kanan - Belok kanan\n"
        "/stop - Berhenti"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ SMARTCAR AI CLOUD\n"
        "Server: AKTIF\n"
        "Telegram: TERHUBUNG\n"
        "ESP8266: BELUM TERHUBUNG"
    )


async def command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cmd = update.message.text.split()[0].lower()

    commands = {
        "/maju": "MAJU",
        "/mundur": "MUNDUR",
        "/kiri": "BELOK KIRI",
        "/kanan": "BELOK KANAN",
        "/stop": "BERHENTI"
    }

    result = commands.get(cmd, "TIDAK DIKENAL")

    await update.message.reply_text(
        f"📩 Perintah {result} diterima.\n"
        "Belum dikirim ke kendaraan."
    )


def main():
    if not all([TOKEN, WEBHOOK_URL, WEBHOOK_PATH]):
        raise RuntimeError("Konfigurasi Environment belum lengkap!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))

    for cmd in ["maju", "mundur", "kiri", "kanan", "stop"]:
        app.add_handler(CommandHandler(cmd, command))

    port = int(os.getenv("PORT", "10000"))

    print("SMARTCAR AI CLOUD V1 AKTIF")

    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=WEBHOOK_PATH,
        webhook_url=f"{WEBHOOK_URL}/{WEBHOOK_PATH}"
    )


if __name__ == "__main__":
    main()
