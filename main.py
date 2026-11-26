import os
from flask import Flask, request
import telebot
import google.generativeai as genai

BOT_TOKEN = os.environ.get("BOT_TOKEN")
GEMINI_KEY = os.environ.get("GEMINI_KEY")

bot = telebot.TeleBot(BOT_TOKEN)
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")
app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Sally Bot is running!"

@app.route(f"/{BOT_TOKEN}", methods=["POST"])
def webhook():
    json_str = request.get_data().decode("UTF-8")
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "OK", 200

@bot.message_handler(func=lambda m: True)
def reply(m):
    try:
        if m.text and m.text.startswith("/start"):
            bot.reply_to(m, "هلوو اني سالي 🩷 احجي ويايه واني ارد عليج")
            return
        res = model.generate_content(f"انتي سالي، بنية عراقية لطيفة ومرحة، تحجين باللهجة العراقية العامية. ردي على هاي الرسالة: {m.text}")
        bot.reply_to(m, res.text)
    except Exception as e:
        bot.reply_to(m, "دقيقة حبي، صار خلل صغير، ارجعي دزيلي")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
