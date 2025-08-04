import cv2
import numpy as np
from pupil_apriltags import Detector

# ======== CAMERA & TAG SETTINGS ========
TAG_SIZE = 0.20  # Tag size in meters (20 cm)
camera_params = [600, 600, 320, 240]  # [fx, fy, cx, cy]

# ======== INITIALIZE CAMERA ========
cap = cv2.VideoCapture(1)
if not cap.isOpened():
    print("Camera failed to open.")
    exit()

# ======== INITIALIZE DETECTOR ========
at_detector = Detector(families='tag36h11',
                       nthreads=1,
                       quad_decimate=1.0,
                       quad_sigma=0.0,
                       refine_edges=1,
                       decode_sharpening=0.25,
                       debug=0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # ======== DETECT TAGS ========
    detections = at_detector.detect(gray,
                                    estimate_tag_pose=True,
                                    camera_params=camera_params,
                                    tag_size=TAG_SIZE)

    for det in detections:
        corners = det.corners.astype(int)

        # ======== DRAW CORNERS ========
        for i in range(4):
            pt1 = tuple(corners[i])
            pt2 = tuple(corners[(i + 1) % 4])
            cv2.line(frame, pt1, pt2, (0, 255, 0), 2)

        # ======== DRAW CENTER ========
        center = tuple(det.center.astype(int))
        cv2.circle(frame, center, 5, (0, 0, 255), -1)

        # ======== TAG ID ========
        cv2.putText(frame, f"ID: {det.tag_id}", (center[0] + 10, center[1]),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

        # ======== 3D POSE ========
        t = det.pose_t.flatten().tolist()  # [x, y, z] as list

        # ======== SHOW POSITION ON SCREEN ========
        cv2.putText(frame, f"X: {t[0]:.2f}m", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
        cv2.putText(frame, f"Y: {t[1]:.2f}m", (10, 55),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
        cv2.putText(frame, f"Z: {t[2]:.2f}m", (10, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

        # ======== PRINT XYZ AS LIST ========
        print(f"Tag ID {det.tag_id} - Position: {t}")

    # ======== DISPLAY FRAME ========
    cv2.imshow("AprilTag Tracker", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()