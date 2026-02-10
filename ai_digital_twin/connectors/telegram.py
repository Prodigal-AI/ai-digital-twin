import asyncio
from typing import Optional
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from ai_digital_twin.core.orchestrator.orchestrator import Orchestrator
from loguru import logger

class TelegramConnector:
    """
    Plug-and-play connector for Telegram.
    Bridges the Telegram Bot API with the AI Digital Twin Orchestrator.
    """
    def __init__(self, token: str, orchestrator: Orchestrator):
        self.token = token
        self.orchestrator = orchestrator
        self.app = ApplicationBuilder().token(token).build()
        self._setup_handlers()

    def _setup_handlers(self):
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), self.handle_message))

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("I am your AI Digital Twin. How can I help you today?")

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_text = update.message.text
        session_id = str(update.effective_chat.id)
        
        logger.info(f"Bot received: '{user_text}' from {session_id}")
        
        # Invoke orchestrator
        response = await self.orchestrator.run(user_text)
        
        # Reply to user
        await update.message.reply_text(response.get("output", "I'm processing that..."))

    def run(self):
        logger.info("Starting Telegram Bot connector...")
        self.app.run_polling()
