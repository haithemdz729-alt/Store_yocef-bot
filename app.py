import os
import telebot
from fastapi import FastAPI, Request, Response
from bot import bot, init_db, setup_bot

app = FastAPI()

@app.on_event("startup")
async def startup():
    init_db()      # نستدعيو قاعدة البيانات
    setup_bot()    # نستدعيو إعدادات البوت (الأوامر والقائمة)
    render_url = os.environ.get("RENDER_EXTERNAL_URL", "")
    if render_url:
        bot.remove_webhook()
        bot.set_webhook(url=f"{render_url}/webhook")
        print(f"✅ Webhook set to {render_url}/webhook")

@app.post("/webhook")
async def webhook(request: Request):
    try:
        json_string = await request.json()
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return Response(status_code=200)
    except Exception as e:
        print(f"Error: {e}")
        return Response(status_code=200)

@app.get("/")
def index():
    return {"status": "ok"}
