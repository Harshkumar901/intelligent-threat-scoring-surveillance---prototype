import numpy as np
from ultralytics import YOLO

class GestureDetector:
    def __init__(self, persistence_frames=3):
        self.model = YOLO('yolov8n-pose.pt')
        self.persistence_frames = persistence_frames
        self.hands_up_frames = 0

    def detect_hands_up(self, frame):
        results = self.model(frame, verbose=False)
        detected_this_frame = False

        for r in results:
            if r.keypoints is not None and len(r.keypoints) > 0:
                xy = r.keypoints.xy.cpu().numpy()
                conf = r.keypoints.conf.cpu().numpy() if r.keypoints.conf is not None else None

                for i, kpts in enumerate(xy):
                    if len(kpts) >= 11:
                        l_shoulder_y = kpts[5][1]
                        r_shoulder_y = kpts[6][1]
                        l_wrist_y = kpts[9][1]
                        r_wrist_y = kpts[10][1]

                        l_s_conf = conf[i][5] if conf is not None else 1.0
                        r_s_conf = conf[i][6] if conf is not None else 1.0
                        l_w_conf = conf[i][9] if conf is not None else 1.0
                        r_w_conf = conf[i][10] if conf is not None else 1.0

                        # Lowered threshold because wrist confidence drops when raised
                        conf_thresh = 0.35 
                        l_valid = l_s_conf > conf_thresh and l_w_conf > conf_thresh
                        r_valid = r_s_conf > conf_thresh and r_w_conf > conf_thresh

                        if l_valid and r_valid:
                            # Y goes from 0 (top) to height (bottom)
                            # Add a small margin to ensure hands are clearly above shoulders
                            margin = 10
                            if l_wrist_y < (l_shoulder_y - margin) and r_wrist_y < (r_shoulder_y - margin):
                                detected_this_frame = True
                                break
            
            if detected_this_frame:
                break

        if detected_this_frame:
            self.hands_up_frames = min(self.hands_up_frames + 1, self.persistence_frames)
        else:
            # Graceful degrade instead of instant reset to 0 to handle flickering
            self.hands_up_frames = max(0, self.hands_up_frames - 1)

        return self.hands_up_frames >= (self.persistence_frames - 1)
