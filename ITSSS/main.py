import threading
import time
import datetime
import os
import cv2
import numpy as np
import winsound
import csv
import logging
from PIL import Image, ImageDraw, ImageFont
from ultralytics import YOLO

# =====================================================================
# HARDENED OWNERSHIP BRANDING CONSTANTS
# =====================================================================
SYSTEM_SIGNATURE = "ITSSS_ORIGINAL_BUILD_BY_HARSH_PUNIA"
BUILD_AUTHOR = "Harsh Punia"
BUILD_SYSTEM = "ITSSS"

# Initialize logging with authorship signatures
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler("logs/system.log", mode='a', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logging.info("=" * 60)
logging.info(f"SYSTEM SIGNATURE : {SYSTEM_SIGNATURE}")
logging.info(f"BUILD AUTHOR     : {BUILD_AUTHOR}")
logging.info(f"BUILD SYSTEM     : {BUILD_SYSTEM}")
logging.info(f"INITIALIZATION TIME : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
logging.info("=" * 60)

# Attempt to load premium fonts for a modern look
try:
    font_xlarge = ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", 48)
    font_large = ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", 28)
    font_medium = ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", 18)
    font_small = ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", 14)
    font_tiny = ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", 10)
except IOError:
    font_xlarge = ImageFont.load_default()
    font_large = ImageFont.load_default()
    font_medium = ImageFont.load_default()
    font_small = ImageFont.load_default()
    font_tiny = ImageFont.load_default()

from camera.video_stream import VideoStream
from detection.motion_detector import MotionDetector
from detection.mask_detector import MaskDetector
from detection.gesture_detector import GestureDetector
from detection.emotion_detector import EmotionDetector
from alert.alert_manager import AlertManager

# Setup directories & CSV
os.makedirs("logs", exist_ok=True)
os.makedirs("alerts", exist_ok=True)
csv_file = "alerts/alert_log.csv"
if not os.path.exists(csv_file):
    with open(csv_file, mode='w', newline='') as f:
        writer = csv.writer(f)
        # Inject hardened branding into CSV header
        writer.writerow([f"# SYSTEM_SIGNATURE: {SYSTEM_SIGNATURE} | Author: {BUILD_AUTHOR}"])
        writer.writerow(["Timestamp", "Threat Score", "Threat Level", "Motion", "Hands Up", "Mask", "Weapon", "Screenshot"])

def draw_tactical_watermark(frame):
    """
    Draws a semi-transparent dark tactical HUD watermark box directly onto the live camera feed.
    Uses cv2.addWeighted for high-fidelity professional alpha-blending transparency.
    """
    h, w, _ = frame.shape
    
    # HUD box dimensions (accommodates "ITSSS | Developed by Harsh Punia" perfectly)
    wm_w = 265
    wm_h = 32
    margin = 15
    
    # Coordinates for top-right corner of the video frame
    x1 = w - wm_w - margin
    y1 = margin
    x2 = w - margin
    y2 = margin + wm_h
    
    if x1 < 0 or y1 < 0 or x2 > w or y2 > h:
        return frame
        
    # Step 1: Extract ROI (Region of Interest)
    roi = frame[y1:y2, x1:x2]
    
    # Step 2: Create a dark overlay layer
    overlay = roi.copy()
    overlay[:] = (12, 12, 12) # Dark tactical gray background
    
    # Step 3: Blend ROI with dark overlay (35% opacity background box)
    opacity = 0.35
    blended_roi = cv2.addWeighted(overlay, opacity, roi, 1.0 - opacity, 0)
    frame[y1:y2, x1:x2] = blended_roi
    
    # Step 4: Draw a thin neon cyan border (Cyan in BGR is (255, 255, 0))
    cyan_color = (255, 255, 0)
    cv2.rectangle(frame, (x1, y1), (x2, y2), cyan_color, 1)
    
    # Add subtle tactical Corner Ticks for a modern SOC look
    t_len = 4
    cv2.line(frame, (x1, y1), (x1 + t_len, y1), cyan_color, 2)
    cv2.line(frame, (x1, y1), (x1, y1 + t_len), cyan_color, 2)
    cv2.line(frame, (x2, y2), (x2 - t_len, y2), cyan_color, 2)
    cv2.line(frame, (x2, y2), (x2, y2 - t_len), cyan_color, 2)
    cv2.line(frame, (x1, y2), (x1 + t_len, y2), cyan_color, 2)
    cv2.line(frame, (x1, y2), (x1, y2 - t_len), cyan_color, 2)
    cv2.line(frame, (x2, y1), (x2 - t_len, y1), cyan_color, 2)
    cv2.line(frame, (x2, y1), (x2, y1 + t_len), cyan_color, 2)
    
    # Step 5: Draw branding text inside
    text = "ITSSS | Developed by Harsh Punia"
    text_color = (220, 220, 220) # Clean white/gray
    cv2.putText(frame, text, (x1 + 10, y1 + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.38, text_color, 1, cv2.LINE_AA)
    
    # Small cyan active heartbeat dot in corner (pulsing indicator)
    global frame_count
    dot_color = cyan_color if (frame_count // 15) % 2 == 0 else (60, 60, 60)
    cv2.circle(frame, (x2 - 12, y1 + 16), 3, dot_color, -1)
    
    return frame

vs = VideoStream()
motion_detector = MotionDetector()
mask_detector = MaskDetector()
gesture_detector = GestureDetector()
emotion_detector = EmotionDetector()
alert_manager = AlertManager()

# Init YOLOv8 (using Nano for high speed)
yolo_model = YOLO("yolov8n.pt")

# Global state for background thread & UI
last_mask = False
last_mood = False
last_hands_up = False
is_heavy_processing = False
enhance_mode = False

# Lag prevention caching & Alert Cooldown
person_boxes = []
last_danger_alert_time = 0
cooldown_seconds = 5.0

# --- Dashboard UI Setup ---
# Theme Colors (RGB for PIL)
C_NEON = (0, 255, 102)
C_DARK = (15, 15, 15)
C_WARN = (255, 204, 0)
C_DANGER = (255, 51, 51)
C_MOTION = (0, 204, 255)
C_SYSTEM = (51, 102, 255)

# Activity Logs Setup
activity_logs = []
def add_log(msg, level="NORMAL"):
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    activity_logs.insert(0, (ts, msg, level))
    if len(activity_logs) > 15:
        activity_logs.pop()
    
    # Log to internal system log file for auditability and ownership proof
    log_msg = f"{msg} (Level: {level}) [Signature: {SYSTEM_SIGNATURE}]"
    if level == "DANGER":
        logging.warning(log_msg)
    elif level == "WARNING":
        logging.warning(log_msg)
    else:
        logging.info(log_msg)

# Initial mock system logs
add_log("SYSTEM OPTIMAL", "NORMAL")
add_log("CALIBRATING SENSORS", "SYSTEM")

def heavy_detection_worker(frame_copy):
    global last_mask, last_mood, last_hands_up, is_heavy_processing
    try:
        if hasattr(mask_detector, 'detect_mask'):
            m_res = mask_detector.detect_mask(frame_copy)
        else:
            m_res = mask_detector.detect(frame_copy)
            
        mood_res = emotion_detector.detect_danger_mood(frame_copy)
        hands_res = gesture_detector.detect_hands_up(frame_copy)
        
        last_mask = m_res
        last_mood = mood_res
        last_hands_up = hands_res
    except Exception as e:
        print(f"Error in heavy detection: {e}")
    finally:
        is_heavy_processing = False

def calculate_threat_score(person_detected, motion, hands_up, mask, weapon, mood):
    score = 0
    if person_detected: score += 10
    if motion: score += 15
    if hands_up: score += 30
    if mask: score += 25
    if weapon: score += 60
    if mood: score += 20
    
    if weapon and hands_up: score += 20 

    if score >= 60:
        level = "DANGER"
    elif score >= 25:
        level = "WARNING"
    else:
        level = "NORMAL"
        
    return score, level

# Create main window
cv2.namedWindow("ITSSS - SOC DASHBOARD", cv2.WINDOW_NORMAL)
cv2.resizeWindow("ITSSS - SOC DASHBOARD", 1280, 720)

frame_count = 0
last_score = 0
last_level_str = ""

last_weapon = False
obj = False
fps = 0

# Fixed Canvas Dimensions for our 70/30 layout
CANVAS_W = 1280
CANVAS_H = 720
TOP_H = 50
BOT_H = 150
SIDE_W = 380
FEED_W = CANVAS_W - SIDE_W
FEED_H = CANVAS_H - TOP_H - BOT_H

while True:
    loop_start = time.time()
    frame = vs.get_frame()
    if frame is None:
        break

    frame_count += 1
    
    if enhance_mode:
        lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        cl = clahe.apply(l)
        limg = cv2.merge((cl,a,b))
        frame = cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)
        kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
        frame = cv2.filter2D(frame, -1, kernel)

    # Apply tactical watermark directly onto live camera feed
    frame = draw_tactical_watermark(frame)

    # 1. Native Detections
    motion = motion_detector.detect(frame)
    if motion and frame_count % 30 == 0:
        add_log("MOTION DETECTED", "MOTION")
        
    # 2. YOLOv8 Detections (Person, Weapon, Object)
    if frame_count % 2 != 0:
        results = yolo_model(frame, verbose=False)
        old_persons = len(person_boxes)
        person_boxes.clear()
        
        last_weapon = False
        obj = False
        
        for r in results:
            for box in r.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                cls = int(box.cls[0])
                
                if cls == 0: # Person
                    person_boxes.append((x1, y1, x2, y2, conf))
                elif cls in [34, 43]: # Baseball bat, Knife
                    last_weapon = True
                elif cls in [24, 26, 28]: # Backpack, Handbag, Suitcase
                    obj = True
                    
        if len(person_boxes) > old_persons:
            add_log("PERSON DETECTED", "WARNING")
        if last_weapon and frame_count % 30 == 0:
            add_log("WEAPON DETECTED", "DANGER")
        if obj and frame_count % 30 == 0:
            add_log("OBJECT DETECTED", "MOTION")

    # 3. Async Heavy Detections
    if frame_count % 5 == 0 and not is_heavy_processing:
        is_heavy_processing = True
        frame_copy = frame.copy()
        threading.Thread(target=heavy_detection_worker, args=(frame_copy,), daemon=True).start()

    person_detected = len(person_boxes) > 0
    score, level = calculate_threat_score(
        person_detected=person_detected,
        motion=motion,
        hands_up=last_hands_up,
        mask=last_mask,
        weapon=last_weapon,
        mood=last_mood
    )

    if level != last_level_str:
        add_log(f"ALERT LEVEL: {level}", level)
        last_level_str = level

    # 4. Danger Alert Actions
    current_time = time.time()
    if level == "DANGER":
        if current_time - last_danger_alert_time > cooldown_seconds:
            last_danger_alert_time = current_time
            winsound.PlaySound("SystemHand", winsound.SND_ALIAS | winsound.SND_ASYNC)
            ts_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            shot_name = f"alerts/alert_{ts_str}.jpg"
            cv2.imwrite(shot_name, frame)
            with open(csv_file, mode='a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([ts_str, score, level, motion, last_hands_up, last_mask, last_weapon, shot_name])

    # 5. Draw Tactical YOLO Overlays onto frame
    bgr_neon = (C_NEON[2], C_NEON[1], C_NEON[0])
    for (x1, y1, x2, y2, conf) in person_boxes:
        # Corner tracking markers
        thickness = 2
        l = 20
        cv2.line(frame, (x1, y1), (x1+l, y1), bgr_neon, thickness)
        cv2.line(frame, (x1, y1), (x1, y1+l), bgr_neon, thickness)
        cv2.line(frame, (x2, y1), (x2-l, y1), bgr_neon, thickness)
        cv2.line(frame, (x2, y1), (x2, y1+l), bgr_neon, thickness)
        cv2.line(frame, (x1, y2), (x1+l, y2), bgr_neon, thickness)
        cv2.line(frame, (x1, y2), (x1, y2-l), bgr_neon, thickness)
        cv2.line(frame, (x2, y2), (x2-l, y2), bgr_neon, thickness)
        cv2.line(frame, (x2, y2), (x2, y2-l), bgr_neon, thickness)
        # Bounding box
        cv2.rectangle(frame, (x1, y1), (x2, y2), bgr_neon, 1)
        # Tactical Label
        label = f"PERSON {int(conf*100)}%"
        cv2.rectangle(frame, (x1, y1-25), (x1 + 120, y1), bgr_neon, -1)
        cv2.putText(frame, label, (x1+5, y1-8), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1)

    # ---------------------------------------------------------
    # BUILD DASHBOARD LAYOUT
    # ---------------------------------------------------------
    # Create Matte Black Canvas
    canvas = np.full((CANVAS_H, CANVAS_W, 3), (10, 10, 10), dtype=np.uint8)
    
    # Place Resized Camera Feed into Canvas Left Zone
    resized_frame = cv2.resize(frame, (FEED_W, FEED_H))
    
    # CRT Scanline/Noise effect
    if frame_count % 3 == 0:
        overlay = resized_frame.copy()
        for y in range(0, FEED_H, 4):
            cv2.line(overlay, (0, y), (FEED_W, y), (0,0,0), 1)
        cv2.addWeighted(overlay, 0.15, resized_frame, 0.85, 0, resized_frame)
        
    canvas[TOP_H:TOP_H+FEED_H, 0:FEED_W] = resized_frame

    # Convert to PIL for sharp, futuristic UI drawing
    pil_canvas = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
    d = ImageDraw.Draw(pil_canvas)

    # --- TOP BAR ---
    d.rectangle([0, 0, CANVAS_W, TOP_H], fill=(20, 20, 20), outline=C_NEON, width=1)
    d.text((20, 12), "CAM-01 |", font=font_medium, fill=C_NEON)
    if frame_count % 20 < 10:
        d.text((105, 12), "LIVE", font=font_medium, fill=C_DANGER)
    
    d.text((CANVAS_W//2 - 100, 12), "ITSSS - SOC SYSTEM", font=font_medium, fill=(150,150,150))
    d.text((CANVAS_W - 200, 12), datetime.datetime.now().strftime("%H:%M:%S"), font=font_medium, fill=C_NEON)
    if frame_count % 30 < 15:
        d.ellipse([CANVAS_W - 220, 18, CANVAS_W - 208, 30], fill=C_DANGER)

    # --- RIGHT SIDEBAR (ACTIVITY LOG) ---
    d.rectangle([FEED_W, TOP_H, CANVAS_W, TOP_H+FEED_H], fill=(15, 15, 15), outline=C_NEON, width=1)
    d.text((FEED_W + 20, TOP_H + 20), "ACTIVITY LOG", font=font_large, fill=C_NEON)
    d.line([(FEED_W + 20, TOP_H + 55), (CANVAS_W - 20, TOP_H + 55)], fill=C_NEON, width=1)
    
    y_offset = TOP_H + 70
    for ts, msg, lvl in activity_logs:
        c = C_NEON
        if lvl == "WARNING": c = C_WARN
        elif lvl == "DANGER": c = C_DANGER
        elif lvl == "MOTION": c = C_MOTION
        elif lvl == "SYSTEM": c = C_SYSTEM
        
        d.text((FEED_W + 20, y_offset), f"[{ts}]", font=font_small, fill=(150,150,150))
        d.text((FEED_W + 90, y_offset), msg, font=font_small, fill=c)
        y_offset += 25

    # --- BOTTOM HUD PANEL ---
    hud_y = TOP_H + FEED_H
    d.rectangle([0, hud_y, CANVAS_W, CANVAS_H], fill=(20, 20, 20), outline=C_NEON, width=1)
    
    # 1. Threat Score
    threat_color = C_NEON
    if level == "WARNING": threat_color = C_WARN
    elif level == "DANGER": threat_color = C_DANGER
    
    d.text((30, hud_y + 20), "THREAT SCORE", font=font_medium, fill=(150,150,150))
    d.text((30, hud_y + 50), f"{score:.1f}", font=font_xlarge, fill=threat_color)
    d.text((220, hud_y + 20), "LEVEL", font=font_medium, fill=(150,150,150))
    d.text((220, hud_y + 55), level, font=font_large, fill=threat_color)

    # 2. Analytics (Center)
    cx = 450
    d.text((cx, hud_y + 20), "MOTION", font=font_medium, fill=(150,150,150))
    d.rectangle([cx+80, hud_y + 25, cx+280, hud_y + 40], outline=(100,100,100), width=1)
    if motion: d.rectangle([cx+80, hud_y + 25, cx+200, hud_y + 40], fill=C_MOTION)
        
    d.text((cx, hud_y + 60), "OBJECT", font=font_medium, fill=(150,150,150))
    d.rectangle([cx+80, hud_y + 65, cx+280, hud_y + 80], outline=(100,100,100), width=1)
    if obj: d.rectangle([cx+80, hud_y + 65, cx+240, hud_y + 80], fill=C_NEON)
        
    d.text((cx, hud_y + 100), "MOOD", font=font_medium, fill=(150,150,150))
    d.text((cx+80, hud_y + 100), "DANGER" if last_mood else "NEUTRAL", font=font_medium, fill=C_DANGER if last_mood else C_MOTION)

    # 3. Status Indicators (Right)
    ix = 850
    def draw_indicator(x, y, label, active, is_alert=False):
        color = C_NEON if active and not is_alert else ((100,100,100) if not active else C_DANGER)
        d.rectangle([x, y, x+15, y+15], outline=color, fill=color if active else None, width=1)
        d.text((x+25, y-2), label, font=font_medium, fill=color if active else (150,150,150))

    draw_indicator(ix, hud_y + 20, "HANDS UP", last_hands_up)
    draw_indicator(ix, hud_y + 60, "MASK", last_mask)
    draw_indicator(ix, hud_y + 100, "WEAPON DETECTED", last_weapon, is_alert=True)
    
    # Optional overlay text over feed
    d.text((15, TOP_H + FEED_H - 60), "RES: 1280x720", font=font_small, fill=C_NEON)

    # Convert back to OpenCV
    final_frame = cv2.cvtColor(np.array(pil_canvas), cv2.COLOR_RGB2BGR)

    am_level = "LOW"
    if level == "DANGER": am_level = "CRITICAL"
    elif level == "WARNING": am_level = "HIGH"
    alert_manager.handle(score, am_level)

    # Show dashboard
    cv2.imshow("ITSSS - SOC DASHBOARD", final_frame)

    # FPS Calc
    fps = 1.0 / (time.time() - loop_start)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('e'):
        enhance_mode = not enhance_mode

vs.release()
cv2.destroyAllWindows()
