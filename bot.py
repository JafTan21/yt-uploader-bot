from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

from typing import Final

from Uploader import Uploader

TOKEN: Final = "7456434008:AAEpHN97yf_ZC8M-fK4tclvjIuG6pH0HqDw"
BOT_USERNAME: Final = "@yt_uploader2025_bot"

# commands


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f'hi, {update.effective_user.first_name}! Starting test bot right now.')
    print(update)

# responses


async def response_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uploader = Uploader(update.message.text)
    vid_url = await uploader.VideoDownloadAndUpload()
    await update.message.reply_text(f'Video: {vid_url}')


async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'error: {context.error}. (by: {update.update_id})')

app = Application.builder().token(TOKEN).build()

# commands
app.add_handler(CommandHandler("start", start_command))

# responses


async def t(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("testing")

app.add_handler(MessageHandler(filters.COMMAND, t))
app.add_handler(MessageHandler(filters.TEXT, response_handler))

app.add_error_handler(error)

print()

print("pooling...")
app.run_polling(3)
