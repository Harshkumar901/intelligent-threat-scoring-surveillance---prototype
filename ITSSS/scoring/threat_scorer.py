class ThreatScorer:
    def __init__(self):
        pass

    def calculate(self, motion=False, obj=False, mask=False, mood=False, hands_up=False):
        score = 0
        if motion:
            score += 10
        if obj:
            score += 20
        if mask:
            score += 20
        if mood:
            score += 30
        if hands_up:
            score += 70

        # Cap score at 100
        score = min(score, 100)

        # Determine alert level
        if score >= 80:
            level = "CRITICAL"
        elif score >= 60:
            level = "HIGH"
        elif score >= 30:
            level = "MEDIUM"
        else:
            level = "LOW"

        return score, level
