import os

from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)


load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("📚 Conteúdo", callback_data="conteudo"),
        ],
        [
            InlineKeyboardButton("💳 Comprar acesso", callback_data="comprar"),
        ],
        [
            InlineKeyboardButton("ℹ️ Ajuda", callback_data="ajuda"),
        ],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Olá! 👋\n\n"
        "Bem-vindo ao nosso bot!\n"
        "Escolha uma opção abaixo:",
        reply_markup=reply_markup,
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "conteudo":
        await query.edit_message_text(
            "📚 Conteúdo\n\n"
            "O conteúdo ficará disponível aqui."
        )

    elif query.data == "comprar":
        await query.edit_message_text(
            "💳 Comprar acesso\n\n"
            "Em breve vamos integrar o pagamento."
        )

    elif query.data == "ajuda":
        await query.edit_message_text(
            "ℹ️ Ajuda\n\n"
            "Escolha uma opção no menu para continuar."
        )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", menu))
    app.add_handler(CommandHandler("menu", menu))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Bot iniciado...")
    app.run_polling()


if __name__ == "__main__":
    main()