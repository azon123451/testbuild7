import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import json

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен вашего бота (получите у @BotFather в Telegram)
BOT_TOKEN = '8346882502:AAG2NZrnV6poZOx9lK3hbEUfUn75vAS1Xgo'

# URL вашего веб-приложения (замените на ваш URL после деплоя)
WEB_APP_URL = 'http://localhost:5000'  # Для локальной разработки
# WEB_APP_URL = 'https://your-domain.com'  # Для продакшена

# ID администраторов (добавьте свой Telegram ID)
ADMIN_IDS = [123456789]  # Замените на ваш Telegram ID


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start"""
    user = update.effective_user
    
    # Создаем кнопки
    keyboard = [
        [KeyboardButton("🛍️ Открыть магазин", web_app=WebAppInfo(url=WEB_APP_URL))],
        [KeyboardButton("📋 Мои заказы")],
    ]
    
    # Если пользователь админ, добавляем кнопку админ-панели
    if user.id in ADMIN_IDS:
        keyboard.append([KeyboardButton("⚙️ Админ панель", web_app=WebAppInfo(url=f"{WEB_APP_URL}/admin"))])
    
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    welcome_message = f"""
🌬️ Добро пожаловать в Vape Shop, {user.first_name}!

У нас вы можете:
• Просмотреть каталог товаров
• Добавить товары в корзину
• Оформить заказ с доставкой

Нажмите кнопку "🛍️ Открыть магазин" для начала покупок!
    """
    
    await update.message.reply_text(
        welcome_message.strip(),
        reply_markup=reply_markup
    )


async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик нажатия на кнопки"""
    text = update.message.text
    
    if text == "Старт":
        # Отправляем команду /start в чат
        await update.message.reply_text('/start')
        await update.message.reply_text('Команда /start была отправлена! ✅')
    
    elif text == "📋 Мои заказы":
        # Здесь можно добавить функционал просмотра заказов
        await update.message.reply_text(
            "📦 Ваши заказы:\n\n"
            "Эта функция в разработке. Скоро вы сможете просматривать историю своих заказов."
        )


async def handle_web_app_data(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик данных из Web App"""
    try:
        data = json.loads(update.effective_message.web_app_data.data)
        
        if data.get('action') == 'new_order':
            order_id = data.get('order_id')
            total = data.get('total')
            
            # Отправляем подтверждение пользователю
            await update.message.reply_text(
                f"✅ Ваш заказ №{order_id} принят!\n"
                f"💰 Сумма: {total} ₽\n\n"
                "Менеджер свяжется с вами в ближайшее время для подтверждения."
            )
            
            # Уведомляем админов о новом заказе
            for admin_id in ADMIN_IDS:
                try:
                    await context.bot.send_message(
                        chat_id=admin_id,
                        text=f"🔔 Новый заказ №{order_id}\n"
                             f"👤 От: {update.effective_user.first_name} (@{update.effective_user.username})\n"
                             f"💰 Сумма: {total} ₽"
                    )
                except Exception as e:
                    logger.error(f"Ошибка отправки уведомления админу {admin_id}: {e}")
        
    except Exception as e:
        logger.error(f"Ошибка обработки данных Web App: {e}")


async def my_orders(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда для просмотра заказов"""
    await update.message.reply_text(
        "📦 Ваши заказы:\n\n"
        "Эта функция в разработке. Скоро вы сможете просматривать историю своих заказов."
    )


async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда для доступа к админ-панели"""
    user_id = update.effective_user.id
    
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("⛔ У вас нет доступа к админ-панели.")
        return
    
    keyboard = [[InlineKeyboardButton("⚙️ Открыть админ панель", web_app=WebAppInfo(url=f"{WEB_APP_URL}/admin"))]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🔧 Админ панель\n\n"
        "Здесь вы можете:\n"
        "• Управлять товарами\n"
        "• Просматривать заказы\n"
        "• Изменять статусы заказов",
        reply_markup=reply_markup
    )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок"""
    logger.error(f'Update {update} caused error {context.error}')


def main() -> None:
    """Запуск бота"""
    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()

    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("orders", my_orders))
    application.add_handler(CommandHandler("admin", admin))
    
    # Обработчик данных из Web App
    application.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle_web_app_data))
    
    # Обработчик текстовых сообщений (кнопок)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_button))
    
    # Регистрируем обработчик ошибок
    application.add_error_handler(error_handler)

    # Запускаем бота
    logger.info('Бот запущен!')
    logger.info(f'Web App URL: {WEB_APP_URL}')
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()

