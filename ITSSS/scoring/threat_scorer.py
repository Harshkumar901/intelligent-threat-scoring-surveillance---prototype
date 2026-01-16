class ThreatScorer:
    def calculate(self, motion, mask, object_detected):
        score = 0
        if motion:
            score += 20
        if mask:
            score += 30
        if object_detected:
            score += 50
        return score
