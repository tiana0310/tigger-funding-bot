# Tigger Funding Bot

Telegram бот для отслеживания криптовалютного спреда (аналог Dagger Funding Bot).

## Команды
- /start — приветствие
- /track <COIN> <THRESHOLD> — добавить монету для отслеживания
- /list — показать список монет
- /stop — удалить все отслеживания

## Установка и запуск

1. Добавить токен от BotFather в переменные окружения:
TELEGRAM_TOKEN=<твой токен>

2. Установить зависимости:
pip install -r requirements.txt

3. Запустить бота:
python tigger_bot.py

## Зависимости
- python-telegram-bot==20.6
- aiohttp