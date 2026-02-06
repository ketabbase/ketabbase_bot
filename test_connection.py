"""
اسکریپت تست اتصال ربات تلگرام
این اسکریپت فقط اتصال را بررسی می‌کند و ربات را اجرا نمی‌کند
"""

import requests
import json
import sys
import io

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BOT_TOKEN = "8500640799:AAHyfGUM9sVWYtOfETGNSphqtmAQXa-b19o"
TARGET_USER_ID = 989586985

print("=" * 50)
print("تست اتصال ربات تلگرام")
print("=" * 50)

# تست 1: بررسی اعتبار توکن ربات
print("\n[1] بررسی اعتبار توکن ربات...")
try:
    response = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getMe", timeout=10)
    if response.status_code == 200:
        data = response.json()
        if data.get("ok"):
            bot_info = data.get("result", {})
            print(f"   [موفق] توکن معتبر است")
            print(f"   نام ربات: {bot_info.get('first_name')}")
            print(f"   یوزرنیم: @{bot_info.get('username')}")
        else:
            print(f"   [خطا] {data.get('description')}")
    else:
        print(f"   [خطا] کد وضعیت HTTP: {response.status_code}")
except Exception as e:
    print(f"   [خطا] {str(e)}")

# تست 2: بررسی امکان ارسال پیام به کاربر هدف
print("\n[2] بررسی امکان ارسال پیام به کاربر هدف...")
try:
    # فقط بررسی می‌کنیم که آیا می‌توانیم پیام ارسال کنیم (بدون ارسال واقعی)
    # برای این کار از getChat استفاده می‌کنیم
    response = requests.get(
        f"https://api.telegram.org/bot{BOT_TOKEN}/getChat",
        params={"chat_id": TARGET_USER_ID},
        timeout=10
    )
    if response.status_code == 200:
        data = response.json()
        if data.get("ok"):
            chat_info = data.get("result", {})
            print(f"   [موفق] می‌توانید به این کاربر پیام ارسال کنید")
            print(f"   نام: {chat_info.get('first_name', 'N/A')}")
            print(f"   یوزرنیم: @{chat_info.get('username', 'N/A')}")
        else:
            error_desc = data.get('description', 'Unknown error')
            if "chat not found" in error_desc.lower():
                print(f"   [هشدار] کاربر پیدا نشد یا ربات را بلاک کرده است")
                print(f"   [نکته] مطمئن شوید که کاربر ربات را استارت کرده باشد")
            else:
                print(f"   [خطا] {error_desc}")
    else:
        print(f"   [خطا] کد وضعیت HTTP: {response.status_code}")
except Exception as e:
    print(f"   [خطا] {str(e)}")

# تست 3: بررسی ساختار کد
print("\n[3] بررسی ساختار کد ربات...")
try:
    with open("bot.py", "r", encoding="utf-8") as f:
        code = f.read()
        
    checks = {
        "BOT_TOKEN تعریف شده": "BOT_TOKEN" in code,
        "TARGET_USER_ID تعریف شده": "TARGET_USER_ID" in code,
        "تابع start وجود دارد": "async def start" in code,
        "تابع get_alias وجود دارد": "async def get_alias" in code,
        "تابع get_post وجود دارد": "async def get_post" in code,
        "ConversationHandler تعریف شده": "ConversationHandler" in code,
    }
    
    all_ok = True
    for check_name, check_result in checks.items():
        status = "[موفق]" if check_result else "[خطا]"
        print(f"   {status} {check_name}")
        if not check_result:
            all_ok = False
    
    if all_ok:
        print("\n   [نتیجه] ساختار کد صحیح است ✓")
    else:
        print("\n   [نتیجه] برخی مشکلات در ساختار کد وجود دارد")
        
except Exception as e:
    print(f"   [خطا] {str(e)}")

print("\n" + "=" * 50)
print("برای اجرای ربات:")
print("1. ابتدا کتابخانه را نصب کنید: pip install python-telegram-bot")
print("2. سپس ربات را اجرا کنید: python bot.py")
print("3. در تلگرام با ربات خود صحبت کنید و /start را بزنید")
print("=" * 50)
