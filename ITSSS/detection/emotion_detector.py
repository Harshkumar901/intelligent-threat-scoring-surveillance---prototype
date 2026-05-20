import cv2
from fer.fer import FER

class EmotionDetector:
    def __init__(self):
        # Using default Haar cascade instead of MTCNN to prevent heavy threading locks
        self.detector = FER(mtcnn=False)
        self.danger_emotions = {"angry", "fear", "disgust", "surprise"}

    def detect_danger_mood(self, frame):
        try:
            if frame is None or frame.size == 0:
                return False
            
            # Since we switched to MTCNN, it strictly expects an RGB formatted image
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            faces = self.detector.detect_emotions(rgb_frame)
            
            if not faces:
                return False
                
            for face in faces:
                emotions = face.get("emotions", {})
                if not emotions:
                    continue
                    
                # Identify the dominant emotion
                dominant_emotion = max(emotions, key=emotions.get)
                
                # Check if it's one of the danger moods
                if dominant_emotion in self.danger_emotions:
                    return True
                    
            return False
            
        except Exception as e:
            print(f"Emotion detection error: {e}")
            return False
