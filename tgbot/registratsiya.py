from telegram import ReplyKeyboardMarkup, KeyboardButton, Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes, ConversationHandler
from asgiref.sync import sync_to_async
from users.models import Customer
from django.conf import settings

ISM, FAMILIYA, YOSH, JINS, RAQAM = range(5)


async def tekshir(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    exists = await sync_to_async(Customer.objects.filter(tg_id=user_id).exists)()

    if exists:
        await update.message.reply_text("Siz avval ro'yxatdan o'tgansiz")
        return ConversationHandler.END

    await update.message.reply_text("Marhamat, ismingizni kiriting:")
    return ISM


async def ism(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['ism'] = update.message.text
    await update.message.reply_text("Familiyangizni kiriting:")
    return FAMILIYA


async def familiya(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['familiya'] = update.message.text
    await update.message.reply_text("Yoshingizni kiriting:")
    return YOSH


async def yosh(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if not text.isdigit():
        await update.message.reply_text("Iltimos, yoshni faqat raqamda kiriting:")
        return YOSH

    context.user_data['yosh'] = int(text)

    markup = ReplyKeyboardMarkup([["Erkak", "Ayol"]], resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text("Jinsingizni tanlang:", reply_markup=markup)
    return JINS


async def jins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    jins_map = {"Erkak": "M", "Ayol": "F"}

    if text not in jins_map:
        await update.message.reply_text("Iltimos, tugmalardan birini tanlang:")
        return JINS

    context.user_data['jins'] = jins_map[text]

    button = KeyboardButton(text="Telefon kontaktingizni ulashing", request_contact=True)
    markup = ReplyKeyboardMarkup([[button]], resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text("Telefon raqamingizni yuboring (tugma orqali):", reply_markup=markup)
    return RAQAM


async def raqam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.contact:
        await update.message.reply_text("O'ynashmang tugma orqali raqamingizni yiboring!!!")
        return RAQAM

    user_id = update.effective_user.id
    data = context.user_data
    raqam = update.message.contact.phone_number
    data['raqam'] = raqam

    await sync_to_async(Customer.objects.create)(
        tg_id=user_id,
        ism=data.get('ism'),
        familiya=data.get('familiya'),
        yosh=data.get('yosh'),
        jins=data.get('jins'),
        raqam=update.message.contact.phone_number,
    )

    await update.message.reply_text(
        "Royxatdan o'tganingiz uchun rahmat ",
        reply_markup=ReplyKeyboardRemove()
    )

    jins_text = "Erkak" if data.get('jins') == 'M' else "Ayol"
    adminga_xabar = (
        " Yangi foydalanuvchi ro'yxatdan o'tdi\n"
        f" Ismi: {data.get('ism')}\n"
        f" familiyasi: {data.get('familiya')}\n"
        f" yoshi: {data.get('yosh')}\n"
        f" jinsi: {jins_text}\n"
        f" raqami: {data.get('raqam')}\n"
        f" tg idisi: {user_id}"
    )
    await context.bot.send_message(chat_id=settings.ADMIN_ID, text=adminga_xabar)

    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Bekor qilindi.", reply_markup=ReplyKeyboardRemove())
    return ConversationHandler.END