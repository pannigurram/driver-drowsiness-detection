import cv2
import time
from picamera2 import Picamera2

# -----------------------------
# DRIVER DROWSINESS DETECTION
# Raspberry Pi 3B+
# -----------------------------

# Load OpenCV Haar cascades
face_path = "/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml"
eye_path = "/usr/share/opencv4/haarcascades/haarcascade_eye.xml"

face_cascade = cv2.CascadeClassifier(face_path)
eye_cascade = cv2.CascadeClassifier(eye_path)

if face_cascade.empty() or eye_cascade.empty():
    raise RuntimeError("Could not load Haar cascade files.")

# Initialize Raspberry Pi camera
picam2 = Picamera2()
picam2.configure(
    picam2.create_preview_configuration(
        main={"format": "RGB888", "size": (640, 480)}
    )
)
picam2.start()
time.sleep(2)

# Detection settings
closed_eye_frames = 0
DROWSY_THRESHOLD = 30
alert_start = None
ALERT_DURATION = 5

print("Driver Monitoring System Started")

try:
    while True:

        # Capture frame
        frame = picam2.capture_array()

        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)

        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray, scaleFactor=1.3, minNeighbors=5
        )

        eyes_detected = 0

        for (x, y, w, h) in faces:

            cv2.rectangle(
                frame, (x, y), (x + w, y + h),
                (0, 255, 0), 2
            )

            # Detect eyes inside face region
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]

            eyes = eye_cascade.detectMultiScale(
                roi_gray, scaleFactor=1.1, minNeighbors=5
            )

            eyes_detected = len(eyes)

            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(
                    roi_color,
                    (ex, ey),
                    (ex + ew, ey + eh),
                    (255, 0, 0), 2
                )

        # Basic eye-absence based monitoring
        if len(faces) > 0 and eyes_detected == 0:
            closed_eye_frames += 1
        else:
            closed_eye_frames = 0
            alert_start = None

        # Drowsiness alert
        if closed_eye_frames >= DROWSY_THRESHOLD:

            if alert_start is None:
                alert_start = time.time()

            elapsed = time.time() - alert_start

            cv2.putText(
                frame,
                "WARNING: POSSIBLE DROWSINESS!",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 0, 0),
                2
            )

            if elapsed <= ALERT_DURATION:
                cv2.putText(
                    frame,
                    "PLEASE STAY ALERT",
                    (150, 240),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 0, 0),
                    3
                )

        else:
            cv2.putText(
                frame,
                "DRIVER ALERT",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        cv2.imshow("Driver Drowsiness Detection", frame)

        # Press Q to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    picam2.stop()
    cv2.destroyAllWindows()
    print("System Stopped")
