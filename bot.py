
import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = str(os.environ["ADMIN_CHAT_ID"])

API = f"https://api.telegram.org/bot{TOKEN}/"

def request(method, data=None):
    body = urllib.parse.urlencode(data or {}).encode()
    req = urllib.request.Request(API + method, data=body)
    with urllib.request.urlopen(req, timeout=40) as response:
        return json.loads(response.read())

def send_message(chat_id, text):
    request("sendMessage", {
        "chat_id": chat_id,
        "text": text
    })

def main():
    offset = 0
    print("MRKT scanner bot started")

    while True:
        try:
            result = request("getUpdates", {
                "offset": offset,
                "timeout": 30
            })

            for update in result.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat_id = str(message.get("chat", {}).get("id", ""))
                text = message.get("text", "")

                if chat_id != ADMIN_ID:
                    continue

                if text == "/start":
                    send_message(
                        chat_id,
                        "Привет! MRKT Floor Scanner запущен. "
                        "Порог уведомлений: 15% ниже Floor."
                    )

        except Exception as error:
            print("Error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
