import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Token Railway Environment se le (local test ke liye token variable set kar lo)
TOKEN = os.getenv("7116649595:AAHSs-9_-jQrpyEZ4wUNk2XRbm_uyzac8jU")

# ===== COMMAND HANDLERS =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🎮 Teen Patti Game shuru! Commands dekhne ke liye /help likhiye.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    commands = """
📋 Teen Patti Bot Commands:
/start - Game shuru karein
/join - Table join karein
/leave - Table chhod dein
/deal - Cards distribute karein
/bet <amount> - Bet lagayen
/call - Current bet match karein
/raise <amount> - Bet badhayein
/fold - Haath chhod dein
/show - Final showdown karein
/blind - Blind bet lagayen
/balance - Apna balance dekhein
/leaderboard - Top players dekhein
/help - Commands list
/rules - Game ke rules
"""
    await update.message.reply_text(commands)

async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📜 Teen Patti ke rules:\n1. Har player ko 3 cards milte hain.\n2. Betting clockwise hoti hai.\n3. Highest hand jeet ta hai.")

# ===== AUTO REPLY FOR EVERY MESSAGE =====
async def reply_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    await update.message.reply_text(f"🤖 Aapne likha: {user_message}\nTeen Patti khelne ke liye /join likhiye!")

# ===== MAIN APP =====
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("rules", rules))

    # Auto reply for non-command text
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_all))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
