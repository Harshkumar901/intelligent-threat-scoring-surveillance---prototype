from camera.video_stream import VideoStream
from detection.motion_detector import MotionDetector
from detection.mask_detector import MaskDetector
from detection.object_detector import ObjectDetector
from scoring.threat_scorer import ThreatScorer
from alert.alert_manager import AlertManager
import cv2

vs = VideoStream()
motion_detector = MotionDetector()
mask_detector = MaskDetector()
object_detector = ObjectDetector()
scorer = ThreatScorer()
alert_manager = AlertManager()

while True:
    frame = vs.get_frame()
    if frame is None:
        break

    # Detection flags
    motion = motion_detector.detect(frame)
    mask = mask_detector.detect(frame)
    obj = object_detector.detect_large_object(frame, motion)


    # Score calculation
    score = scorer.calculate(motion, mask, obj)

    # Decide alert level
    if score >= 80:
        level = "HIGH"
        color = (0, 0, 255)
    elif score >= 40:
        level = "MEDIUM"
        color = (0, 165, 255)
    else:
        level = "LOW"
        color = (0, 255, 0)

    # ---- VISUAL OVERLAY ----
    cv2.putText(frame, f"Threat Score: {score}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.putText(frame, f"Motion: {'YES' if motion else 'NO'}", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    cv2.putText(frame, f"Mask: {'YES' if mask else 'NO'}", (10, 85),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    cv2.putText(frame, f"Object: {'YES' if obj else 'NO'}", (10, 110),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    cv2.putText(frame, f"Alert Level: {level}", (10, 145),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    # Alert handling (log-based)
    alert_manager.handle(score)

    cv2.imshow("ITSSS - Intelligent Surveillance", frame)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

vs.release()
cv2.destroyAllWindows()
