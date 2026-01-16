from alert.notifier import TelegramNotifier

class AlertManager:
    def __init__(self):
        self.current_state = "LOW"

        # 🔴 REPLACE with your real values
        BOT_TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"
        CHAT_ID = "PASTE_YOUR_CHAT_ID_HERE"


        self.notifier = TelegramNotifier(BOT_TOKEN, CHAT_ID)

    def handle(self, score):
        if score >= 80 and self.current_state != "HIGH":
            message = (
                "🚨 HIGH ALERT 🚨\n"
                f"Threat Score: {score}\n"
                "Action required immediately."
            )
            print(message)
            self.notifier.send_alert(message)
            self.current_state = "HIGH"

        elif score >= 40 and self.current_state != "MEDIUM":
            print("⚠️ MEDIUM ALERT: Suspicious activity detected")
            self.current_state = "MEDIUM"

        elif score < 40 and self.current_state != "LOW":
            print("ℹ️ LOW ALERT: Situation normal")
            self.current_state = "LOW"
