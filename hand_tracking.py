import serial
import time
import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision
from pathlib import Path

model_path = str(Path(__file__).parent / "hand_landmarker.task")

options = vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(
        model_asset_path=model_path
    ),
    running_mode=vision.RunningMode.IMAGE,
    num_hands=1
)

detector = vision.HandLandmarker.create_from_options(options)


arduino = serial.Serial("COM4", 115200)
time.sleep(2)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    result = detector.detect(image)

    for hand in result.hand_landmarks:
        fingers = []

        # Thumb detection
        if abs(hand[4].x - hand[9].x) > abs(hand[3].x - hand[9].x):
            fingers.append(1)
        else:
            fingers.append(0)

        # Other four fingers
        for tip in [8, 12, 16, 20]:
            if hand[tip].y < hand[tip - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        command = "".join(str(f) for f in fingers)
        arduino.write((command + "\n").encode())
        print(command)

        for landmark in hand:
            h, w, _ = frame.shape

            x = int(landmark.x * w)
            y = int(landmark.y * h)

            cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

    cv2.imshow("Hand Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
detector.close()
arduino.write(b"00000\n")
arduino.close()