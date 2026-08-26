import cv2
from ultralytics import YOLO

# Load both trained models
drowsy_model = YOLO(
    "runs/detect/train/weights/best.pt"
)

eye_model = YOLO(
    "runs/detect/train-2/weights/best.pt"
)

print("Drowsy model loaded:")
print(drowsy_model.names)

print("Eye model loaded:")
print(eye_model.names)


# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Could not open webcam")
    exit()


while True:

    ret, frame = cap.read()

    if not ret:
        print("ERROR: Could not read frame")
        break


    # ========================================================
    # DROWSY MODEL
    # ========================================================

    drowsy_results = drowsy_model.predict(
        source=frame,
        conf=0.40,
        verbose=False
    )


    # ========================================================
    # EYE MODEL
    # ========================================================

    eye_results = eye_model.predict(
        source=frame,
        conf=0.40,
        verbose=False
    )


    # ========================================================
    # DRAW BOTH RESULTS ON SAME FRAME
    # ========================================================

    annotated_frame = frame.copy()

    annotated_frame = drowsy_results[0].plot(
        img=annotated_frame
    )

    annotated_frame = eye_results[0].plot(
        img=annotated_frame
    )


    # ========================================================
    # DISPLAY
    # ========================================================

    cv2.imshow(
        "Drowsiness Detection",
        annotated_frame
    )


    # ========================================================
    # QUIT
    # ========================================================

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()

cv2.destroyAllWindows()