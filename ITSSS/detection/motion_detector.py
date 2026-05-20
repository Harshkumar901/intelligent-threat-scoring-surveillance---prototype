import cv2

class MotionDetector:
    def __init__(self):
        # Use instantaneous consecutive-frame differencing
        # This guarantees "motion" drops to NO the moment movement stops
        self.prev_frame = None

    def detect(self, frame):
        # Convert to grayscale and blur heavily to remove camera noise
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        if self.prev_frame is None:
            self.prev_frame = gray
            return False

        # Absolute difference between current and immediate previous frame
        frame_delta = cv2.absdiff(self.prev_frame, gray)
        _, thresh = cv2.threshold(frame_delta, 25, 255, cv2.THRESH_BINARY)
        
        thresh = cv2.dilate(thresh, None, iterations=2)

        # Always update previous frame so static objects disappear instantly
        self.prev_frame = gray

        # If more than 1000 pixels changed, trigger motion
        return cv2.countNonZero(thresh) > 1000
