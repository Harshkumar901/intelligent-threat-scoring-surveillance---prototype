import cv2
import os
import numpy as np
import urllib.request

class MaskDetector:
    def __init__(self, model_path='mask_detector.h5'):
        self.model_path = model_path
        self.mask_net = None
        self.has_model = False
        
        # OpenCV face detection using Haar Cascade
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        
        # Fallback mouth/smile cascade for missing deep learning model
        self.mouth_cascade_path = cv2.data.haarcascades + 'haarcascade_smile.xml'
        self.mouth_cascade = cv2.CascadeClassifier(self.mouth_cascade_path) if os.path.exists(self.mouth_cascade_path) else None

        # Load deep learning model if it exists
        if os.path.exists(self.model_path):
            try:
                from tensorflow.keras.models import load_model
                # Try to load the Keras model
                self.mask_net = load_model(self.model_path)
                self.has_model = True
            except Exception:
                self.has_model = False

    def detect_mask(self, frame):
        try:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            # Detect faces
            faces = self.face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

            if len(faces) == 0:
                return False

            for (x, y, w, h) in faces:
                # ---- Method A: Deep Learning Model ----
                if self.has_model:
                    y1, y2 = max(0, y), min(frame.shape[0], y+h)
                    x1, x2 = max(0, x), min(frame.shape[1], x+w)
                    face_roi = frame[y1:y2, x1:x2]
                    
                    if face_roi.size == 0:
                        continue
                        
                    face_rgb = cv2.cvtColor(face_roi, cv2.COLOR_BGR2RGB)
                    face_resized = cv2.resize(face_rgb, (224, 224))
                    face_array = np.expand_dims(face_resized, axis=0).astype(np.float32) / 255.0

                    # Predict mask probability
                    preds = self.mask_net.predict(face_array, verbose=0)
                    
                    # Typical index 0 = Mask, index 1 = No Mask
                    if preds.shape[1] == 2:
                        if preds[0][0] > preds[0][1]:
                            return True
                    elif preds.shape[1] == 1:
                        if preds[0][0] > 0.5:
                            return True
                            
                # ---- Method B: Heuristic Fallback ----
                else:
                    if self.mouth_cascade is None:
                        return False
                        
                    # Extract roughly the lower half of the detected face (where the mouth is)
                    roi_gray = gray[y + int(h/2):y + h, x:x + w]
                    mouths = self.mouth_cascade.detectMultiScale(roi_gray, scaleFactor=1.2, minNeighbors=3)
                    
                    # If we found a human face, but their mouth is entirely occluded (0 mouths detected),
                    # we heuristically conclude they are wearing a mask.
                    if len(mouths) == 0:
                        return True
                        
            return False

        except Exception as e:
            print(f"Mask detection error: {e}")
            return False

    def detect(self, frame):
        return self.detect_mask(frame)
