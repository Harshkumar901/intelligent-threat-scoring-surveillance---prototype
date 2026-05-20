import requests
import threading

class TelegramNotifier:
    def __init__(self, bot_token, chat_id):
        self.bot_token = bot_token
        self.chat_id = chat_id

    def send_alert(self, message):
        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        data = {
            "chat_id": self.chat_id,
            "text": message
        }
        
        def _send():
            try:
                requests.post(url, data=data, timeout=5)
            except Exception as e:
                print(f"Telegram alert failed: {e}")
                
        threading.Thread(target=_send, daemon=True).start()
