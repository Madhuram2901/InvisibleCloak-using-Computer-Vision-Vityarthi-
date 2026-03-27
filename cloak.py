try:
    import cv2
except ImportError as e:
    raise ImportError("Failed to import 'cv2'. Install it with: pip install opencv-python") from e

try:
    import numpy as np
except ImportError as e:
    raise ImportError("Failed to import 'numpy'. Install it with: pip install numpy") from e

import time

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Unable to open camera (index 0)")

time.sleep(2)

ret, background = cap.read()
for i in range(30):
    ret, bg_candidate = cap.read()
    if ret:
        background = bg_candidate

if background is None:
    cap.release()
    cv2.destroyAllWindows()
    raise RuntimeError("Failed to capture background frame from camera")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret or frame is None:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower_blue = np.array([90, 100, 50])
    upper_blue = np.array([140, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    mask = cv2.GaussianBlur(mask, (7, 7), 0)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=1)

    mask_inv = cv2.bitwise_not(mask)

    background_area = cv2.bitwise_and(background, background, mask=mask)
    frame_area = cv2.bitwise_and(frame, frame, mask=mask_inv)

    output = cv2.addWeighted(background_area, 1, frame_area, 1, 0)

    cv2.imshow("Invisible Cloak - Blue", output)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
