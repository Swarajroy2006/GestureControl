import cv2
import mediapipe as mp
import numpy as np
import time

from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import screen_brightness_control as sbc


# MediaPipe Hand Setup 
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
drawer = mp.solutions.drawing_utils


# Audio (Volume) Setup 
speakers = AudioUtilities.GetSpeakers()
interface = speakers.Activate(
    IAudioEndpointVolume._iid_,
    CLSCTX_ALL,
    None
)
volume_control = cast(interface, POINTER(IAudioEndpointVolume))

min_vol, max_vol = volume_control.GetVolumeRange()[:2]


#Initial Values 
current_volume = 50
current_brightness = 50

SMOOTHING = 5.0
MIN_DISTANCE = 15
MAX_DISTANCE = 220


# Webcam Setup 
cap = cv2.VideoCapture(0)
prev_time = 0


def calculate_fps(prev):
    current = time.time()
    fps_val = 1 / (current - prev) if prev else 0
    return fps_val, current


while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)

    fps, prev_time = calculate_fps(prev_time)

    volume_display = current_volume
    brightness_display = current_brightness
    muted = False

    if result.multi_hand_landmarks and result.multi_handedness:
        for landmarks, hand_info in zip(
            result.multi_hand_landmarks,
            result.multi_handedness
        ):
            hand_type = hand_info.classification[0].label
            h, w, _ = frame.shape

            thumb = landmarks.landmark[4]
            index = landmarks.landmark[8]

            x1, y1 = int(thumb.x * w), int(thumb.y * h)
            x2, y2 = int(index.x * w), int(index.y * h)

            drawer.draw_landmarks(
                frame,
                landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            cv2.circle(frame, (x1, y1), 8, (255, 0, 255), -1)
            cv2.circle(frame, (x2, y2), 8, (255, 0, 255), -1)
            cv2.line(frame, (x1, y1), (x2, y2), (255, 0, 255), 2)

            distance = np.hypot(x2 - x1, y2 - y1)

            # -------- Right Hand → Volume Control --------
            if hand_type == "Right":
                if distance < MIN_DISTANCE + 5:
                    muted = True
                    target_volume = 0
                else:
                    target_volume = np.interp(
                        distance,
                        [MIN_DISTANCE, MAX_DISTANCE],
                        [0, 100]
                    )

                current_volume += (target_volume - current_volume) / SMOOTHING
                volume_db = np.interp(
                    current_volume,
                    [0, 100],
                    [min_vol, max_vol]
                )
                volume_control.SetMasterVolumeLevel(volume_db, None)
                volume_display = current_volume

            # -------- Left Hand → Brightness Control --------
            if hand_type == "Left":
                target_brightness = np.interp(
                    distance,
                    [MIN_DISTANCE, MAX_DISTANCE],
                    [0, 100]
                )
                current_brightness += (
                    target_brightness - current_brightness
                ) / SMOOTHING

                brightness_display = current_brightness
                try:
                    sbc.set_brightness(int(current_brightness))
                except Exception:
                    pass


    # --------------------UI Drawing ---------------
    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Volume Indicator
    vol_center = (550, 120)
    cv2.circle(frame, vol_center, 60, (200, 200, 200), 2)
    cv2.ellipse(
        frame,
        vol_center,
        (60, 60),
        -90,
        0,
        int(360 * volume_display / 100),
        (0, 255, 0),
        6
    )
    cv2.putText(
        frame,
        f"VOL {int(volume_display)}%",
        (480, 210),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Brightness Indicator
    bright_center = (100, 120)
    cv2.circle(frame, bright_center, 60, (200, 200, 200), 2)
    cv2.ellipse(
        frame,
        bright_center,
        (60, 60),
        -90,
        0,
        int(360 * brightness_display / 100),
        (0, 255, 255),
        6
    )
    cv2.putText(
        frame,
        f"BRT {int(brightness_display)}%",
        (30, 210),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )

    if muted:
        cv2.putText(
            frame,
            "MUTED",
            (430, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )

    cv2.imshow("Left Hand: Brightness | Right Hand: Volume", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
