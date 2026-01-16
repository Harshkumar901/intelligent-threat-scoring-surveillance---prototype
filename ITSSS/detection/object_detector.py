import cv2

class ObjectDetector:
    def __init__(self):
        self.object_frames = 0

    def detect_large_object(self, frame, motion_detected):
        # If no motion, no object
        if not motion_detected:
            self.object_frames = 0
            return False

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5,5), 0)

        # Use adaptive threshold instead of fixed
        thresh = cv2.adaptiveThreshold(
            blur, 255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV,
            11, 2
        )

        contours, _ = cv2.findContours(
            thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        detected = False

        for cnt in contours:
            area = cv2.contourArea(cnt)
            if 3000 < area < 20000:   # Ignore body-sized blobs
                detected = True
                break

        # Persistence check
        if detected:
            self.object_frames += 1
        else:
            self.object_frames = 0

        return self.object_frames >= 5
