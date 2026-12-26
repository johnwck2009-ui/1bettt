import os
import logging

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

ACCOUNT_URL = "https://t.me/CS1BETgame?start=telegram"
IMAGE_URL = (
    "https://raw.githubusercontent.com/johnwck2009-ui/1bettt/main/"
    "4c0b0f5d-2a38-4167-9c0a-1e5b02085f81.jpeg"
)

WELCOME_TEXT = (
    "🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!\n\n"
    f"🔗បង្កើតអាខោន: {ACCOUNT_URL}"
)


def welcome_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("បង្កើតអាខោន", url=ACCOUNT_URL)]
    ])


async def start(update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_photo(
        photo=IMAGE_URL,
        caption=WELCOME_TEXT,
        reply_markup=welcome_keyboard(),
    )


def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("Please set the BOT_TOKEN environment variable.")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))

    logger.info("Bot is starting...")
    app.run_polling()


if __name__ == "__main__":
    main()
