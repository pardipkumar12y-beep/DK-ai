import os
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "9051791548:AAGiBL4b9Uz9dWi8EEajd58okXhCbP0eOWQ")
KEY = "DK-VIP-MQH4QN"

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    if message and message.text:
        # उपयोगकर्ता के संदेश का उत्तर दें और कुंजी भेजें
        reply_text = f"नमस्कार! आपकी कुंजी है: {KEY}"
        await message.reply_text(reply_text)

def main():
    application = ApplicationBuilder().token(TOKEN).build()
    
    # सभी आने वाले टेक्स्ट संदेशों पर ऑटो-रिप्लाई हैंडलर जोड़ें
    echo_handler = MessageHandler(filters.TEXT &amp; (~filters.COMMAND), auto_reply)
    application.add_handler(echo_handler)
    
    print("बॉट शुरू हो गया है...")
    application.run_polling()

if __name__ == '__main__':
    main()
