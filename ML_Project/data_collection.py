print("Script is running...")

import cv2
import mediapipe as mp
import csv
import os

# Mediapipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# Dataset folder
if not os.path.exists("dataset"):
    os.makedirs("dataset")

# Open CSV file
with open("dataset/gesture.csv", mode="a", newline="") as f:
    csv_writer = csv.writer(f)

    cap = cv2.VideoCapture(0)
    print("Camera started. Press 'q' to quit.")
    print("Press 'f' for fist, 'p' for palm, 't' for two fingers, 'u' for thumbs up")

    while True:
        success, img = cap.read()
        if not success:
            print("Camera read failed.")
            break

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        result = hands.process(img_rgb)

        landmarks = []
        if result.multi_hand_landmarks:
            for handLms in result.multi_hand_landmarks:
                mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)
                for lm in handLms.landmark:
                    landmarks.extend([lm.x, lm.y, lm.z])

        cv2.imshow("AI Hand Tracking - Data Collection", img)
        key = cv2.waitKey(1) & 0xFF

        # Quit
        if key == ord('q'):
            break

        # Save gesture based on key
        if landmarks:
            if key == ord('f'):
                csv_writer.writerow(landmarks + ["fist"])
                print("Fist collected!")
            elif key == ord('p'):
                csv_writer.writerow(landmarks + ["palm"])
                print("Palm collected!")
            elif key == ord('t'):
                csv_writer.writerow(landmarks + ["two_fingers"])
                print("Two fingers collected!")
            elif key == ord('u'):
                csv_writer.writerow(landmarks + ["thumbs_up"])
                print("Thumbs up collected!")

cap.release()
cv2.destroyAllWindows()





