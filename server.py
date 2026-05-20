from flask import Flask, request
from flask_cors import CORS
import telebot

app = Flask(__name__)

CORS(app)

TOKEN = "8970074025:AAEXg_Wjk8U9JsIdz0Pk4DbJMOhhwepTiWM"

CHAT_ID = "6779726660"

bot = telebot.TeleBot(TOKEN)

@app.route('/webhook', methods=['POST'])

def webhook():

    data = request.json

    pair = data.get("pair","EUR/USD OTC")

    signal = data.get("signal","شراء")

    time = data.get("time","الآن")

    msg = f"""

🚨 إشارة جديدة

📊 الأصل: {pair}

📈 العملية: {signal}

⏰ وقت الدخول: {time}

⌛ مدة الصفقة: 1 دقيقة

🔥 TradingView Alert

"""

    bot.send_message(CHAT_ID,msg)

    print(msg)

    return "OK"

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)