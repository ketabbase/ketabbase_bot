import logging
import json
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    CallbackQueryHandler,
    filters,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Use BOT_TOKEN from environment on Render/Heroku, else fallback (for local run)
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8500640799:AAHyfGUM9sVWYtOfETGNSphqtmAQXa-b19o")
CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

ALIAS, POST = range(2)
user_data = {}
pending_posts = {}
_post_id_counter = 0


def load_config():
    try:
        if os.path.exists(CONFIG_PATH):
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception as e:
        logger.error(f"Error loading config: {e}")
    return {"admin_id": 989586985, "channel_id": "-1003778706004"}


def save_config(config):
    try:
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        logger.error(f"Error saving config: {e}")
        return False


def get_admin_id(context):
    if context and context.bot_data.get("config"):
        return context.bot_data["config"].get("admin_id", 989586985)
    return load_config().get("admin_id", 989586985)


def get_channel_id(context):
    if context and context.bot_data.get("config"):
        return context.bot_data["config"].get("channel_id", "-1003778706004")
    return load_config().get("channel_id", "-1003778706004")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    user = update.effective_user
    await update.message.reply_text(
        f"سلام {user.first_name}! 👋\n\n"
        "من به شما کمک می‌کنم تا یک پست ارسال کنید.\n\n"
        "لطفاً نام مستعار خود را وارد کنید:"
    )
    return ALIAS


async def get_alias(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    user_id = update.effective_user.id
    alias = update.message.text
    if user_id not in user_data:
        user_data[user_id] = {}
    user_data[user_id]["alias"] = alias
    await update.message.reply_text(
        "عالی! ✅\n\n" "حالا لطفاً محتوای پست خود را بنویسید:"
    )
    return POST


async def get_post(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    user_id = update.effective_user.id
    post_content = update.message.text
    alias = user_data.get(user_id, {}).get("alias", "نامشخص")

    post_text = f"📝 {post_content}\n\n👤 {alias}\n\n🔗 @birjand_uni_twitter"

    global _post_id_counter
    _post_id_counter += 1
    post_id = _post_id_counter
    pending_posts[post_id] = {"alias": alias, "content": post_content, "full_text": post_text}

    admin_id = get_admin_id(context)
    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("✅ تایید و ارسال به کانال", callback_data=f"approve_{post_id}"),
                InlineKeyboardButton("❌ رد", callback_data=f"reject_{post_id}"),
            ]
        ]
    )

    try:
        await context.bot.send_message(
            chat_id=admin_id,
            text="📬 پست جدید در انتظار تایید:\n\n" + post_text,
            reply_markup=keyboard,
        )
        await update.message.reply_text(
            "✅ پست شما ارسال شد!\n\n"
            "پست به مدیر ارسال شده و پس از تایید در کانال منتشر می‌شود."
        )
        if user_id in user_data:
            del user_data[user_id]
    except Exception as e:
        logger.error(f"Error sending message to admin: {e}")
        del pending_posts[post_id]
        await update.message.reply_text(
            "❌ متأسفانه خطایی در ارسال پست شما رخ داد.\n" "لطفاً بعداً دوباره تلاش کنید."
        )
    return ConversationHandler.END


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    admin_id = get_admin_id(context)
    if query.from_user.id != admin_id:
        await query.answer("فقط مدیر می‌تواند تایید یا رد کند.", show_alert=True)
        return

    data = query.data
    if not data.startswith("approve_") and not data.startswith("reject_"):
        return
    try:
        post_id = int(data.split("_")[1])
    except (IndexError, ValueError):
        return

    post = pending_posts.pop(post_id, None)
    if not post:
        await query.edit_message_text(
            query.message.text + "\n\n⚠️ این پست قبلاً پردازش شده است."
        )
        return

    if data.startswith("approve_"):
        channel_id = get_channel_id(context)
        try:
            await context.bot.send_message(chat_id=channel_id, text=post["full_text"])
            await query.edit_message_text(
                query.message.text + "\n\n✅ تایید شده و در کانال منتشر شد."
            )
        except Exception as e:
            logger.error(f"Error sending to channel: {e}")
            pending_posts[post_id] = post
            await query.edit_message_text(
                query.message.text + f"\n\n❌ خطا در ارسال به کانال: {str(e)}"
            )
    else:
        await query.edit_message_text(query.message.text + "\n\n❌ رد شده.")


async def cmd_setadmin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    admin_id = get_admin_id(context)
    if user_id != admin_id:
        await update.message.reply_text("⛔ فقط مدیر فعلی می‌تواند مدیر جدید تنظیم کند.")
        return
    if not context.args or len(context.args) != 1:
        await update.message.reply_text(
            "استفاده: /setadmin <شناسه عددی کاربر>\n\n"
            "مثال: /setadmin 123456789\n\n"
            "برای پیدا کردن شناسه کاربر، از ربات @userinfobot در تلگرام استفاده کنید."
        )
        return
    try:
        new_admin_id = int(context.args[0])
    except ValueError:
        await update.message.reply_text("❌ شناسه مدیر باید یک عدد باشد.")
        return
    config = load_config()
    config["admin_id"] = new_admin_id
    if save_config(config):
        if context.bot_data.get("config") is None:
            context.bot_data["config"] = {}
        context.bot_data["config"]["admin_id"] = new_admin_id
        await update.message.reply_text(
            f"✅ مدیر با موفقیت تغییر کرد.\nشناسه مدیر جدید: {new_admin_id}"
        )
    else:
        await update.message.reply_text("❌ خطا در ذخیره تنظیمات.")


async def cmd_setchannel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id != get_admin_id(context):
        await update.message.reply_text("⛔ فقط مدیر می‌تواند کانال را تنظیم کند.")
        return
    if not context.args or len(context.args) != 1:
        await update.message.reply_text(
            "استفاده: /setchannel <شناسه کانال یا @username>\n\n"
            "مثال: /setchannel -1003778706004\n"
            "یا: /setchannel @birjand_uni_twitter"
        )
        return
    channel = context.args[0].strip()
    config = load_config()
    config["channel_id"] = channel
    if save_config(config):
        if context.bot_data.get("config") is None:
            context.bot_data["config"] = {}
        context.bot_data["config"]["channel_id"] = channel
        await update.message.reply_text(f"✅ کانال تنظیم شد: {channel}")
    else:
        await update.message.reply_text("❌ خطا در ذخیره تنظیمات.")


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    user_id = update.effective_user.id
    if user_id in user_data:
        del user_data[user_id]
    await update.message.reply_text(
        "عملیات لغو شد. برای شروع مجدد از /start استفاده کنید."
    )
    return ConversationHandler.END


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"Update {update} caused error {context.error}")
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "خطایی رخ داد. لطفاً دوباره تلاش کنید یا از /start برای شروع مجدد استفاده کنید."
        )


def main():
    config = load_config()

    application = Application.builder().token(BOT_TOKEN).build()
    application.bot_data["config"] = config

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            ALIAS: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_alias)],
            POST: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_post)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    application.add_handler(conv_handler)
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(CommandHandler("setadmin", cmd_setadmin))
    application.add_handler(CommandHandler("setchannel", cmd_setchannel))
    application.add_error_handler(error_handler)

    logger.info("ربات در حال راه‌اندازی است...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
