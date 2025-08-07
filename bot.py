import  telebot
from  config import TOCEN
from  database import  init_db
from handlers.admin import register_admin_handler
from handlers.user import register_user_handler
from handlers.event import send_event_handler



bot = telebot.TeleBot(TOCEN)


init_db()

register_user_handler(bot)
register_admin_handler(bot)
send_event_handler(bot)


bot.infinity_polling()