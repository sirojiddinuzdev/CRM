# Telegram CRM API

Django REST Framework asosida qurilgan CRM tizimi. Telegram bot orqali mijozlar ro'yxatdan o'tadi , ro'yhatdan o'tgan mijoz malumotlari adminga yuborib turiladi, ma'lumotlar REST API orqali boshqariladi.

## O'rnatish

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser

## Ishga tushirish

python manage.py runserver      # API server
python manage.py run_bot        # Telegram bot

## API Endpoints

- POST /api/auth-token/ — token olish
- GET/POST /api/customers/ — mijozlar ro'yxati / yaratish
- GET/PUT/DELETE /api/customers/<id>/ — bitta mijoz bilan ishlash
