import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pesan = (
        "🤖 SMARTCAR AI CLOUD V1\n\n"
        "Bot berhasil aktif!\n\n"
        "Perintah tersedia:\n"
        "/status - Status server\n"
        "/maju - Perintah maju\n"
        "/mundur - Perintah mundur\n"
        "/kiri - Perintah kiri\n"
        "/kanan - Perintah kanan\n"
        "/stop - Berhenti\n"
    )

    await update.message.reply_text(pesan)


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ SMARTCAR AI CLOUD\n"
        "Server: AKTIF\n"
        "Telegram: TERHUBUNG\n"
        "ESP8266: BELUM TERHUBUNG"
    )


async def command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    perintah = update.message.text

    nama = {
        "/maju": "MAJU",
        "/mundur": "MUNDUR",
        "/kiri": "BELOK KIRI",
        "/kanan": "BELOK KANAN",
        "/stop": "BERHENTI"
    }

    hasil = nama.get(perintah, "TIDAK DIKENAL")

    if perintah == "/stop":
        pesan = "🛑 Perintah STOP diterima."
    else:
        pesan = f"📩 Perintah {hasil} diterima.\nBelum dikirim ke kendaraan."

    await update.message.reply_text(pesan)


def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN belum diatur!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))

    for cmd in ["maju", "mundur", "kiri", "kanan", "stop"]:
        app.add_handler(CommandHandler(cmd, command))

    print("SMARTCAR AI CLOUD V1 AKTIF")

    app.run_polling()


if __name__ == "__main__":
    main()
