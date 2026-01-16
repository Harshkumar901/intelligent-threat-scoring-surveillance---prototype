import time

class EscalationTimer:
    def start(self, seconds=5):
        for i in range(seconds, 0, -1):
            print(f"Escalation in {i} seconds...")
            time.sleep(1)
