import os
from dotenv import load_dotenv
from alert.notifier import TelegramNotifier

load_dotenv()

class AlertManager:
    def __init__(self):
        self.current_state = "LOW"

        BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "REPLACE_ME")
        CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "REPLACE_ME")

        self.notifier = TelegramNotifier(BOT_TOKEN, CHAT_ID)

    def handle(self, score, level):
        if level == "CRITICAL" and self.current_state != "CRITICAL":
            message = (
                "🚨 CRITICAL ALERT 🚨\n"
                f"Threat Score: {score}\n"
                "Action required immediately."
            )
            print(message)
            self.notifier.send_alert(message)
            self.current_state = "CRITICAL"

        elif level == "HIGH" and self.current_state != "HIGH":
            print(f"⚠️ HIGH ALERT: Threat severity escalated (Score: {score})")
            self.current_state = "HIGH"

        elif level == "MEDIUM" and self.current_state != "MEDIUM":
            print(f"⚠️ MEDIUM ALERT: Suspicious activity detected (Score: {score})")
            self.current_state = "MEDIUM"

        elif level == "LOW" and self.current_state != "LOW":
            print(f"ℹ️ LOW ALERT: Situation normal (Score: {score})")
            self.current_state = "LOW"
