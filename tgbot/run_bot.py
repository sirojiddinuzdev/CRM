from django.core.management.base import BaseCommand
from django.conf import settings
from telegram.ext import (
    Application, CommandHandler, MessageHandler, ConversationHandler, filters
)
from tgbot import handlers


class Command(BaseCommand):
    help = "Telegram botni ishga tushirish"

    def handle(self, *args, **options):
        app = Application.builder().token(settings.BOT_TOKEN).build()

        conv_handler = ConversationHandler(
            entry_points=[CommandHandler("start", handlers.tekshir)],
            states={
                handlers.ISM: [MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.ism)],
                handlers.FAMILIYA: [MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.familiya)],
                handlers.YOSH: [MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.yosh)],
                handlers.JINS: [MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.jins)],
                handlers.RAQAM: [MessageHandler(filters.CONTACT | filters.TEXT, handlers.raqam)],
            },
            fallbacks=[CommandHandler("cancel", handlers.cancel)],
        )

        app.add_handler(conv_handler)

        self.stdout.write(self.style.SUCCESS("Bot ishga tushdi..."))
        app.run_polling()