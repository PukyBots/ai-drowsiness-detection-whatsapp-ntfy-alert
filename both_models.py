import cv2
from ultralytics import YOLO

# Load both trained models
drowsy_model = YOLO("runs/detect/train/weights/best.pt")
eye_model = YOLO("runs/detect/train/weights/best.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Model 1: Awake / Drowsy
    drowsy_results = drowsy_model(frame, verbose=False)

    # Model 2: Open / Closed Eyes
    eye_results = eye_model(frame, verbose=False)

    # Display results
    cv2.imshow("Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()