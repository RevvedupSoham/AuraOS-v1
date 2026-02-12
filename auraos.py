"""
AuraOS v1
Gesture-first desktop interaction system for Windows 11.
Author: SOHAM DUTTA
"""


import cv2
import mediapipe as mp
import pyautogui
import time
import numpy as np

# BASIC SETUP
pyautogui.FAILSAFE = False
SCREEN_W, SCREEN_H = pyautogui.size()

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# ACTIVE AREA MAPPING
FRAME_MARGIN_X = 100
FRAME_MARGIN_Y = 80

CLICK_DISTANCE = 40
CLICK_HOLD_TIME = 0.3
click_start_time = None
clicked = False

# CURSOR SMOOTHING
prev_x, prev_y = 0, 0
SMOOTHING = 5

# SCROLL SYSTEM
scroll_state = "IDLE"   # IDLE, DRAGGING, INERTIA
prev_scroll_y = None
scroll_velocity = 0
drag_started = False

SCROLL_THRESHOLD = 15
SCROLL_SPEED = 2.5
INERTIA_DECAY = 0.85

# MAIN LOOP
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    cursor_color = (0, 255, 0)

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        lm = hand.landmark

        # Landmarks
        ix, iy = int(lm[8].x * w), int(lm[8].y * h)
        mx, my = int(lm[12].x * w), int(lm[12].y * h)
        tx, ty = int(lm[4].x * w), int(lm[4].y * h)

        index_pip_y = int(lm[6].y * h)
        middle_pip_y = int(lm[10].y * h)

        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        # ACTIVE AREA CLAMP
        ix = max(FRAME_MARGIN_X, min(ix, w - FRAME_MARGIN_X))
        iy = max(FRAME_MARGIN_Y, min(iy, h - FRAME_MARGIN_Y))

        # CURSOR MOVE
        screen_x = np.interp(ix, (FRAME_MARGIN_X, w - FRAME_MARGIN_X), (0, SCREEN_W))
        screen_y = np.interp(iy, (FRAME_MARGIN_Y, h - FRAME_MARGIN_Y), (0, SCREEN_H))

        curr_x = prev_x + (screen_x - prev_x) / SMOOTHING
        curr_y = prev_y + (screen_y - prev_y) / SMOOTHING

        pyautogui.moveTo(curr_x, curr_y)
        prev_x, prev_y = curr_x, curr_y

        # PINCH CLICK
        pinch_dist = np.hypot(ix - tx, iy - ty)
        is_pinching = pinch_dist < CLICK_DISTANCE

        if is_pinching:
            cursor_color = (0, 255, 255)
            if click_start_time is None:
                click_start_time = time.time()
            elif time.time() - click_start_time >= CLICK_HOLD_TIME:
                if not clicked:
                    pyautogui.click()
                    clicked = True
                    cursor_color = (0, 0, 255)
        else:
            click_start_time = None
            clicked = False

        # SCROLL GESTURE
        index_up = iy < index_pip_y
        middle_up = my < middle_pip_y
        scroll_gesture = index_up and middle_up and not is_pinching

        # DRAG START
        if scroll_gesture and scroll_state == "IDLE":
            scroll_state = "DRAGGING"
            prev_scroll_y = (iy + my) // 2
            scroll_velocity = 0
            drag_started = False

        # DRAGGING
        if scroll_state == "DRAGGING":
            cursor_color = (255, 0, 0)

            if scroll_gesture:
                avg_y = (iy + my) // 2
                delta = avg_y - prev_scroll_y

                if abs(delta) > SCROLL_THRESHOLD:
                    scroll_velocity = -delta * SCROLL_SPEED
                    pyautogui.scroll(int(scroll_velocity))
                    drag_started = True

                prev_scroll_y = avg_y
            else:
                # Only allow inertia if actual drag happened
                if drag_started:
                    scroll_state = "INERTIA"
                else:
                    scroll_state = "IDLE"
                prev_scroll_y = None

        # INERTIA
        if scroll_state == "INERTIA":
            if abs(scroll_velocity) > 1:
                pyautogui.scroll(int(scroll_velocity))
                scroll_velocity *= INERTIA_DECAY
            else:
                scroll_velocity = 0
                scroll_state = "IDLE"

        # VISUALS
        cv2.circle(frame, (ix, iy), 10, cursor_color, -1)
        cv2.rectangle(
            frame,
            (FRAME_MARGIN_X, FRAME_MARGIN_Y),
            (w - FRAME_MARGIN_X, h - FRAME_MARGIN_Y),
            (180, 180, 180),
            2
        )

    cv2.imshow("AuraOS v1 | ESC to exit", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()