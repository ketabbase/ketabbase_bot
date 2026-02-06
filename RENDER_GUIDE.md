# راهنمای استقرار ربات روی Render.com

این راهنما گام‌به‌گام نحوه آپلود و اجرای ربات تلگرام روی Render را توضیح می‌دهد.

---

## پیش‌نیاز

1. حساب کاربری در [Render.com](https://render.com)
2. کد ربات در یک **repository** روی **GitHub** (Render با اتصال به GitHub کار می‌کند)

---

## گام ۱: قرار دادن کد روی GitHub

اگر هنوز کد را روی GitHub نگذاشته‌اید:

1. به [github.com](https://github.com) بروید و وارد شوید.
2. روی **New repository** کلیک کنید.
3. نامی برای repo انتخاب کنید (مثلاً `telegram-post-bot`).
4. **Create repository** را بزنید.
5. روی کامپیوتر خود، در پوشه پروژه (`D:\ketabbase\bots`) یک ترمینال باز کنید و اجرا کنید:

```bash
git init
git add .
git commit -m "Initial commit - Telegram bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

(به‌جای `YOUR_USERNAME` و `YOUR_REPO_NAME` مقادیر خود را بگذارید.)

---

## گام ۲: ثبت‌نام و ورود به Render

1. به [render.com](https://render.com) بروید.
2. روی **Get Started** کلیک کنید.
3. با **GitHub** وارد شوید و دسترسی لازم را به Render بدهید.

---

## گام ۳: ساخت سرویس Background Worker

1. در داشبورد Render روی **New +** کلیک کنید.
2. گزینه **Background Worker** را انتخاب کنید (نه Web Service).
3. در **Connect a repository**، repository ربات خود را انتخاب کنید (یا با **Configure account** ابتدا اتصال به GitHub را انجام دهید).
4. بعد از اتصال، روی **Connect** کنار همان repo کلیک کنید.

---

## گام ۴: تنظیمات سرویس

فیلدهای زیر را پر کنید:

| فیلد | مقدار |
|------|--------|
| **Name** | مثلاً `telegram-post-bot` |
| **Region** | نزدیک‌ترین منطقه (مثلاً Frankfurt) |
| **Branch** | `main` |
| **Root Directory** | خالی بگذارید (اگر ربات در ریشه repo است) |
| **Runtime** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python bot.py` |

---

## گام ۵: تنظیم Environment Variables (متغیرهای محیطی)

1. در همان صفحه به بخش **Environment** بروید.
2. روی **Add Environment Variable** کلیک کنید.
3. این متغیر را حتماً اضافه کنید:

| Key | Value |
|-----|--------|
| `BOT_TOKEN` | توکن ربات تلگرام (مثلاً `8500640799:AAH...`) |

اگر خواستید مدیر و کانال را هم از طریق محیطی عوض کنید، می‌توانید بعداً در کد از `os.environ.get("ADMIN_ID")` و `os.environ.get("CHANNEL_ID")` استفاده کنید؛ در غیر این صورت همان `config.json` داخل repo کافی است.

4. روی **Save** یا **Create Background Worker** کلیک کنید.

---

## گام ۶: استقرار (Deploy)

1. بعد از ذخیره، Render خودکار یک **Deploy** شروع می‌کند.
2. در تب **Logs** می‌توانید خروجی ربات را ببینید.
3. اگر در لاگ چیزی شبیه `ربات در حال راه‌اندازی است...` یا بدون خطا اجرا شود، ربات روی Render در حال اجراست.

---

## گام ۷: تست ربات

1. در تلگرام به ربات خود بروید.
2. دستور `/start` را بزنید و یک پست تستی ارسال کنید.
3. اگر مدیر پست را دریافت کرد و دکمه تایید کار کرد، استقرار درست انجام شده است.

---

## به‌روزرسانی ربات

هر بار که کد را در GitHub به‌روز کنید:

1. در Render به سرویس ربات بروید.
2. از منوی **Manual Deploy** گزینه **Deploy latest commit** را بزنید.

یا با فعال بودن **Auto-Deploy**، با هر `git push` به branch متصل‌شده، استقرار خودکار انجام می‌شود.

---

## نکات مهم

- **نوع سرویس:** حتماً **Background Worker** انتخاب کنید؛ Web Service برای ربات تلگرام مناسب نیست.
- **توکن:** توکن را فقط در Environment Variables قرار دهید و در کد commit نکنید.
- **config.json:** فایل `config.json` (مدیر و کانال) در repo می‌ماند؛ با دستورات `/setadmin` و `/setchannel` داخل ربات هم می‌توانید تغییرشان دهید. روی Render این تغییرات تا وقتی که دیسک پاک نشده در همان instance ذخیره می‌مانند.
- **پلن رایگان:** در پلن رایگان، Worker بعد از مدتی عدم فعالیت ممکن است خواب (sleep) کند؛ برای اجرای همیشگی بدون قطع، پلن پولی لازم است.

---

## عیب‌یابی

| مشکل | کار پیشنهادی |
|------|----------------|
| ربات استارت نمی‌شود | در **Logs** خطا را ببینید؛ معمولاً نصب پکیج یا توکن اشتباه است. |
| خطای `ModuleNotFoundError` | در **Build Command** مطمئن شوید `pip install -r requirements.txt` است. |
| ربات جواب نمی‌دهد | توکن را در Environment چک کنید و یک بار **Manual Deploy** انجام دهید. |

---

## خلاصه دستورات مهم

- **Build:** `pip install -r requirements.txt`
- **Start:** `python bot.py`
- **Environment:** حتماً `BOT_TOKEN` را تنظیم کنید.

با این مراحل می‌توانید ربات را روی Render آپلود و استفاده کنید.
