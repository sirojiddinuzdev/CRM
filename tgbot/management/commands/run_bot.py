from django.core.management.base import BaseCommand
from django.conf import settings
from telegram.ext import (
    Application, CommandHandler, MessageHandler, ConversationHandler, filters
)
from tgbot import registratsiya


class Command(BaseCommand):
    help = "Telegram botni ishga tushirish"

    def handle(self, *args, **options):
        app = Application.builder().token(settings.BOT_TOKEN).build()

        conv_handler = ConversationHandler(
            entry_points=[CommandHandler("start", registratsiya.tekshir)],
            states={
                registratsiya.ISM: [MessageHandler(filters.TEXT & ~filters.COMMAND, registratsiya.ism)],
                registratsiya.FAMILIYA: [MessageHandler(filters.TEXT & ~filters.COMMAND, registratsiya.familiya)],
                registratsiya.YOSH: [MessageHandler(filters.TEXT & ~filters.COMMAND, registratsiya.yosh)],
                registratsiya.JINS: [MessageHandler(filters.TEXT & ~filters.COMMAND, registratsiya.jins)],
                registratsiya.RAQAM: [MessageHandler(filters.CONTACT | filters.TEXT, registratsiya.raqam)],
            },
            fallbacks=[CommandHandler("cancel", registratsiya.cancel)],
        )

        app.add_handler(conv_handler)

        self.stdout.write(self.style.SUCCESS("Bot ishga tushdi..."))
        app.run_polling()