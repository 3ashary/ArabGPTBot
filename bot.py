from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, ContextTypes, filters

TOKEN = 8697535330

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً! أنا ArabGPT Pro 🤖\nاسألني أي شيء."
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "السلام" in text:
        msg = "وعليكم السلام ورحمة الله وبركاته 🌹"
    elif "اسمك" in text:
        msg = "أنا ArabGPT Pro 🤖"
    elif "ازيك" in text or "عامل ايه" in text:
        msg = "تمام الحمد لله، وأنت؟"
    else:
        msg = f"أنت كتبت: {update.message.text}"

    await update.message.reply_text(msg)

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

app.run_polling()
