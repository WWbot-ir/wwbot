import requests
import time
import threading
from flask import Flask

TOKEN = "DECCEB0UCPJIIDKKVVAONPIPIBSAWIEVCOWLBIAMVFCHOSAWHFNEPYOWHJQYZJLF"
BASE_URL = "https://botapi.rubika.ir/v3"

app = Flask(__name__)

def call(method, data=None):
    url = f"{BASE_URL}/{TOKEN}/{method}"
    try:
        res = requests.post(url, json=data or {}, timeout=15)
        return res.json()
    except Exception as e:
        print(f"error in {method}:", e)
        return None

def send_message(chat_id, text):
    return call("sendMessage", {"chat_id": chat_id, "text": text})

def run_bot():
    print("WWBOT started...")
    last_update_time = 0
    while True:
        result = call("getUpdates")
        if result and result.get("status") == "OK":
            updates = result.get("data", {}).get("updates", [])
            for u in updates:
                ut = u.get("update_time", 0)
                if ut <= last_update_time:
                    continue
                last_update_time = ut
                chat_id = u.get("chat_id")
                if not chat_id:
                    continue
                if u.get("type") == "StartedBot":
                    send_message(chat_id, "سلام فرمانده! ربات آماده نبرده. ⚔️")
                elif u.get("type") == "NewMessage":
                    text = u.get("new_message", {}).get("text", "")
                    send_message(chat_id, f"پیام دریافت شد: {text}")
        time.sleep(1)

@app.route("/")
def home():
    return "WWBOT is running!"

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(host="0.0.0.0", port=8080)
