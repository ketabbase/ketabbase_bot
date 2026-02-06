# راهنمای اجرای دائمی ربات تلگرام

## ⚠️ نکته مهم
ربات تا زمانی که در حال اجرا باشد کار می‌کند. اگر کامپیوتر خاموش شود یا برنامه را ببندید، ربات متوقف می‌شود.

## روش‌های اجرای دائمی

### 1️⃣ اجرای محلی با Task Scheduler (ویندوز)

برای اجرای خودکار ربات هنگام روشن شدن کامپیوتر:

1. یک فایل batch بسازید (`start_bot.bat`):
```batch
@echo off
cd /d D:\ketabbase\bots
python bot.py
pause
```

2. در Task Scheduler:
   - Task Scheduler را باز کنید
   - Create Basic Task
   - نام: "Telegram Bot"
   - Trigger: When the computer starts
   - Action: Start a program
   - Program: `D:\ketabbase\bots\start_bot.bat`

### 2️⃣ استفاده از VPS یا سرور ابری (پیشنهاد شده)

#### گزینه‌های رایگان:
- **Render.com** (رایگان)
- **Railway.app** (رایگان)
- **Heroku** (رایگان با محدودیت)
- **PythonAnywhere** (رایگان)

#### گزینه‌های پولی:
- **DigitalOcean** (~$5/ماه)
- **Vultr** (~$5/ماه)
- **AWS EC2** (پرداخت به ازای استفاده)

### 3️⃣ استفاده از systemd (لینوکس)

اگر روی سرور لینوکس اجرا می‌کنید:

1. فایل سرویس بسازید (`/etc/systemd/system/telegram-bot.service`):
```ini
[Unit]
Description=Telegram Bot
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/path/to/bots
ExecStart=/usr/bin/python3 /path/to/bots/bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

2. فعال‌سازی:
```bash
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
```

### 4️⃣ استفاده از PM2 (Node.js Process Manager)

اگر PM2 نصب دارید:
```bash
npm install -g pm2
pm2 start bot.py --interpreter python3 --name telegram-bot
pm2 save
pm2 startup
```

## 🔧 راه‌اندازی روی Render.com (رایگان)

1. به [render.com](https://render.com) بروید و ثبت‌نام کنید
2. New → Web Service
3. اتصال به GitHub repository
4. تنظیمات:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
   - **Plan**: Free

## 📝 نکات مهم

- ✅ ربات باید همیشه در حال اجرا باشد تا پیام‌ها را دریافت کند
- ✅ اگر ربات متوقف شود، پیام‌های جدید را از دست می‌دهد
- ✅ برای اجرای دائمی، استفاده از سرور ابری بهترین گزینه است
- ⚠️ روی کامپیوتر شخصی فقط تا زمانی که روشن است کار می‌کند

## 🧪 تست محلی

برای تست روی کامپیوتر خود:
```bash
python bot.py
```

ربات تا زمانی که پنجره ترمینال باز است کار می‌کند.
