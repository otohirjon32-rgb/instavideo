import telebot
import requests
from bs4 import BeautifulSoup

TOKEN = "8432735511:AAE2TPBblF2JduyAGDsAV2-QRH7qYqbO1lw"  # <-- bu yerga @BotFather dan olgan tokenni yozasan
bot = telebot.TeleBot(TOKEN)

def get_video(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")
    meta = soup.find("meta", property="og:video")
    return meta["content"] if meta else None

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Instagram link yuboring 👇")

@bot.message_handler(func=lambda m: True)
def download(message):
    url = message.text
    bot.reply_to(message, "⏳ Yuklanmoqda...")

    mp4 = get_video(url)

    if not mp4:
        bot.reply_to(message, "❌ Video topilmadi. Private bo‘lishi mumkin.")
        return
    
    bot.send_video(message.chat.id, mp4)

bot.polling(non_stop=True)