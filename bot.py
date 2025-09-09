#!/data/data/com.termux/files/usr/bin/python3
# -*- coding: utf-8 -*-

"""
Telegram bot - bot.py
GitHub uchun tayyorlangan
"""

from telegram import Update, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# BOT TOKEN
BOT_TOKEN = "7660014302:AAGoPz8jRNjkZ8UScuWh5fL4ZKq1qrufdMQ"

# ADMIN ID (xabar yuborish uchun)
ADMIN_ID = 6814831560


# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    keyboard = [
        [KeyboardButton("ℹ️ Ma'lumot"), KeyboardButton("📞 Aloqa")],
        [KeyboardButton("💡 Yordam")]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        f"👋 Salom, {user.first_name}!\nMen sizning Telegram botingizman.\n"
        f"Kerakli bo‘limni tanlang:",
        reply_markup=reply_markup
    )


# Oddiy xabarlar
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "ℹ️ Ma'lumot":
        await update.message.reply_text("Bu bot GitHub uchun yozilgan namuna kod.")
    elif text == "📞 Aloqa":
        await update.message.reply_text("📞 Admin bilan aloqa: @username")
    elif text == "💡 Yordam":
        await update.message.reply_text("❓ Savollaringiz bo‘lsa, shu yerda yozing.")
    else:
        await update.message.reply_text("⚡ Men sizni tushunmadim. Menyudan tanlang.")


# /admin komandasi (faqat admin uchun)
async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == ADMIN_ID:
        await update.message.reply_text("🔐 Admin menyusi ochildi.")
    else:
        await update.message.reply_text("❌ Siz admin emassiz!")


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # komandalar
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin))

    # matnli xabarlar
    app.add_handler(MessageHandler(filters.TEXT, message_handler))

    print("✅ Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
