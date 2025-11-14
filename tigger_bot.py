import os
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TELEGRAM_TOKEN:
    raise ValueError("TELEGRAM_TOKEN не задан. Добавьте его в Environment Render!")

tracked_coins = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я Tigger Funding Bot. Отслеживаю крипто-спреды.")

async def track(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 2:
        await update.message.reply_text("Использование: /track <COIN> <THRESHOLD>")
        return
    coin = context.args[0].upper()
    try:
        threshold = float(context.args[1])
    except ValueError:
        await update.message.reply_text("Порог должен быть числом, например 0.05")
        return
    tracked_coins[coin] = threshold
    await update.message.reply_text(f"Добавлено отслеживание {coin} с порогом {threshold}%")

async def list_coins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not tracked_coins:
        await update.message.reply_text("Список отслеживаемых монет пуст.")
        return
    message = "Отслеживаемые монеты:\n"
    for coin, threshold in tracked_coins.items():
        message += f"{coin}: {threshold}%\n"
    await update.message.reply_text(message)

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tracked_coins.clear()
    await update.message.reply_text("Все отслеживания удалены.")

async def check_spread():
    while True:
        for coin, threshold in tracked_coins.items():
            print(f"Проверка {coin} с порогом {threshold}%")
        await asyncio.sleep(60)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("track", track))
app.add_handler(CommandHandler("list", list_coins))
app.add_handler(CommandHandler("stop", stop))
app.job_queue.run_repeating(lambda context: asyncio.create_task(check_spread()), interval=60, first=5)

print("Tigger Funding Bot запущен!")
app.run_polling()