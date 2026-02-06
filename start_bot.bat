@echo off
chcp 65001 >nul
echo ========================================
echo راه اندازی ربات تلگرام
echo ========================================
echo.

cd /d "%~dp0"

echo بررسی نصب کتابخانه‌ها...
python -c "import telegram" 2>nul
if errorlevel 1 (
    echo کتابخانه python-telegram-bot یافت نشد!
    echo در حال نصب...
    pip install python-telegram-bot
    if errorlevel 1 (
        echo خطا در نصب کتابخانه!
        pause
        exit /b 1
    )
)

echo.
echo شروع ربات...
echo برای توقف ربات، Ctrl+C را فشار دهید
echo.

python bot.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo ربات با خطا متوقف شد!
    echo ========================================
    pause
)
