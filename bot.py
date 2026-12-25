import os
import logging

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main_menu_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🏀 Basketball History", callback_data="history_menu")],
        [InlineKeyboardButton("ℹ️ About", callback_data="about")],
    ])


def about_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Main Menu", callback_data="main")]
    ])


HISTORY = {
    "origins": (
        "🏀 THE ORIGIN OF BASKETBALL\n\n"
        "Basketball was invented in December 1891 by Dr. James Naismith, "
        "a Canadian physical education instructor working in Springfield, Massachusetts, USA.\n\n"
        "He created the game as an indoor activity for students during the winter. "
        "The first version used a soccer ball and two peach baskets. Players had to retrieve "
        "the ball after each successful shot.\n\n"
        "The original game had 13 rules. Basketball quickly spread to schools and communities "
        "around the world."
    ),
    "nba": (
        "🏆 THE NBA: HOW IT BEGAN\n\n"
        "The Basketball Association of America (BAA) was founded in 1946. Its first season "
        "began that year.\n\n"
        "In 1949, the BAA merged with the National Basketball League (NBL), and the combined "
        "organization became the National Basketball Association (NBA).\n\n"
        "Over the decades, the NBA grew into one of the world's best-known professional "
        "basketball leagues."
    ),
    "olympics": (
        "🌍 BASKETBALL AROUND THE WORLD\n\n"
        "Basketball made its Olympic debut as a medal sport at the 1936 Berlin Games. "
        "The final was played outdoors.\n\n"
        "The sport continued to expand internationally through schools, clubs and national "
        "teams. The international governing body, FIBA, was founded in 1932.\n\n"
        "Today, basketball is played and followed across the world."
    ),
    "womens": (
        "🏀 WOMEN'S BASKETBALL\n\n"
        "Women's basketball developed soon after the game was invented. Senda Berenson adapted "
        "the rules for women at Smith College in 1892.\n\n"
        "The Women's National Basketball Association (WNBA) was established in 1996 and began "
        "play in 1997. It has helped showcase generations of outstanding players."
    ),
    "legends": (
        "⭐ LEGENDS OF THE GAME\n\n"
        "Basketball history has been shaped by players from different eras. Some widely "
        "recognized names include:\n\n"
        "• Bill Russell – celebrated for his defense and championships.\n"
        "• Kareem Abdul-Jabbar – known for his longevity and skyhook.\n"
        "• Magic Johnson – renowned for his playmaking.\n"
        "• Michael Jordan – one of the sport's most influential stars.\n"
        "• Kobe Bryant – remembered for his skill and competitive spirit.\n"
        "• LeBron James – recognized for his all-around game and longevity.\n\n"
        "This is a small selection from a much longer history of great players."
    ),
}

TOPICS = [
    ("📜 The Origin of Basketball", "origins"),
    ("🏆 The NBA", "nba"),
    ("🌍 Basketball Around the World", "olympics"),
    ("👟 Women's Basketball", "womens"),
    ("⭐ Legends of the Game", "legends"),
]


def history_keyboard():
    rows = [
        [InlineKeyboardButton(label, callback_data=f"history:{key}")]
        for label, key in TOPICS
    ]
    rows.append([InlineKeyboardButton("⬅️ Main Menu", callback_data="main")])
    return InlineKeyboardMarkup(rows)


WELCOME_TEXT = (
    "Welcome to Basketball History! 🏀\n\n"
    "Explore the origins of basketball, important milestones, the NBA, "
    "women's basketball and legendary players.\n\n"
    "Choose an option below to get started."
)

ABOUT_TEXT = (
    "ℹ️ ABOUT\n\n"
    "Basketball History is a simple educational bot for discovering "
    "the history of basketball, its milestones and influential figures.\n\n"
    "The bot uses built-in information and does not require external APIs."
)


async def start(update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=main_menu_keyboard(),
    )


async def show_history(update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏀 BASKETBALL HISTORY\n\nChoose a topic to explore:",
        reply_markup=history_keyboard(),
    )


async def about(update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        ABOUT_TEXT,
        reply_markup=about_keyboard(),
    )


async def button_handler(update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "main":
        await query.edit_message_text(
            WELCOME_TEXT,
            reply_markup=main_menu_keyboard(),
        )
        return

    if query.data == "about":
        await query.edit_message_text(
            ABOUT_TEXT,
            reply_markup=about_keyboard(),
        )
        return

    if query.data == "history_menu":
        await query.edit_message_text(
            "🏀 BASKETBALL HISTORY\n\nChoose a topic to explore:",
            reply_markup=history_keyboard(),
        )
        return

    if query.data.startswith("history:"):
        key = query.data.split(":", 1)[1]
        text = HISTORY.get(key)
        if text:
            keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("⬅️ All History Topics", callback_data="topics")],
                [InlineKeyboardButton("🏠 Main Menu", callback_data="main")],
            ])
            await query.edit_message_text(text, reply_markup=keyboard)
        return

    if query.data == "topics":
        await query.edit_message_text(
            "🏀 BASKETBALL HISTORY\n\nChoose a topic to explore:",
            reply_markup=history_keyboard(),
        )


async def history_command(update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏀 BASKETBALL HISTORY\n\nChoose a topic to explore:",
        reply_markup=history_keyboard(),
    )


def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("Please set the BOT_TOKEN environment variable.")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("history", history_command))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CallbackQueryHandler(button_handler))

    logger.info("Basketball History bot is starting...")
    app.run_polling()


if __name__ == "__main__":
    main()
