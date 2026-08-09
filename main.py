import cv2
import mediapipe as mp
import util
import pyautogui
from pynput.mouse import Button, Controller
import time
import os

x_min = 1
x_max = 0
y_min = 1
y_max = 0

calibration_done = False
calibration_start_time = None

# ===============================
# Setup
# ===============================
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

running = False
screenshot_timer = None
screenshot_delay = 0.30

smoothening = 1
prev_x, prev_y = 0, 0

click_cooldown = 0.25
last_click_time = 0

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

mouse = Controller()
screen_width, screen_height = pyautogui.size()

frame_reduction = 80
cam_width = 480
cam_height = 360

# ===============================
# MediaPipe Setup
# ===============================
mpHands = mp.solutions.hands
hands = mpHands.Hands(
    static_image_mode=False,
    model_complexity=0,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
    max_num_hands=1
)
mpDraw = mp.solutions.drawing_utils


# ===============================
# Helper Functions
# ===============================
def find_finger_tip(processed):
    if processed.multi_hand_landmarks:
        return processed.multi_hand_landmarks[0].landmark[
            mpHands.HandLandmark.INDEX_FINGER_TIP
        ]
    return None


# ✅ ONLY THIS FUNCTION MODIFIED (Reduced ~20% Performance)
def move_mouse(index_tip):
    global prev_x, prev_y
    global x_min, x_max, y_min, y_max
    global calibration_done, calibration_start_time

    if index_tip is None:
        return

    cam_x = index_tip.x
    cam_y = index_tip.y
    current_time = time.time()

    if calibration_start_time is None:
        calibration_start_time = current_time

    if not calibration_done:
        x_min = min(x_min, cam_x)
        x_max = max(x_max, cam_x)
        y_min = min(y_min, cam_y)
        y_max = max(y_max, cam_y)
        if current_time - calibration_start_time > 2:
            calibration_done = True
            print("Calibration complete")
        return

    if (x_max - x_min) < 0.01 or (y_max - y_min) < 0.01:
        return

    norm_x = (cam_x - x_min) / (x_max - x_min)
    norm_y = (cam_y - y_min) / (y_max - y_min)
    norm_x = max(0, min(norm_x, 1))
    norm_y = max(0, min(norm_y, 1))

    target_x = norm_x * screen_width
    target_y = norm_y * screen_height

    # Single EMA — smooth like a real mouse
    # alpha: 0.1=very smooth  0.2=balanced  0.35=snappy
    alpha = 0.042
    new_x = alpha * target_x + (1 - alpha) * prev_x
    new_y = alpha * target_y + (1 - alpha) * prev_y

    # Dead zone: ignore trembles under 3px
    DEAD_ZONE = 3
    if abs(new_x - prev_x) > DEAD_ZONE or abs(new_y - prev_y) > DEAD_ZONE:
        prev_x, prev_y = new_x, new_y
        pyautogui.moveTo(int(prev_x), int(prev_y))


def is_left_click(landmarks, dist):
    return (
        util.get_angle(landmarks[5], landmarks[6], landmarks[8]) < 50 and
        util.get_angle(landmarks[9], landmarks[10], landmarks[12]) > 120 and
        dist > 40
    )


def is_right_click(landmarks, dist):
    return (
        util.get_angle(landmarks[9], landmarks[10], landmarks[12]) < 50 and
        util.get_angle(landmarks[5], landmarks[6], landmarks[8]) > 120 and
        dist > 40
    )


def is_double_click(landmarks, dist):
    return (
        util.get_angle(landmarks[5], landmarks[6], landmarks[8]) < 50 and
        util.get_angle(landmarks[9], landmarks[10], landmarks[12]) < 50 and
        dist > 40
    )


def is_screenshot_gesture(dist):
    return dist < 30



# ===============================
# STOP FUNCTION — called by GUI
# ===============================
def stop_camera():
    global running
    running = False


# ===============================
# Main
# ===============================
def main():
    global last_click_time, running, screenshot_timer
    global calibration_done, calibration_start_time
    global x_min, x_max, y_min, y_max
    global prev_x, prev_y

    # Reset state so Start works correctly after a Stop
    running = True
    calibration_done = False
    calibration_start_time = None
    x_min, x_max, y_min, y_max = 1, 0, 1, 0
    prev_x, prev_y = 0, 0
    screenshot_timer = None
    last_click_time = 0


    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        cap = cv2.VideoCapture(0, cv2.CAP_MSMF)

    if not cap.isOpened():
        return

    cap.set(3, cam_width)
    cap.set(4, cam_height)

    prev_frame_time = 0

    while running:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)

        frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        processed = hands.process(frameRGB)

        if processed.multi_hand_landmarks:
            hand_landmarks = processed.multi_hand_landmarks[0]
            mpDraw.draw_landmarks(frame, hand_landmarks, mpHands.HAND_CONNECTIONS)

            landmarks_list = [(lm.x, lm.y) for lm in hand_landmarks.landmark]
            index_tip = find_finger_tip(processed)

            p1 = (landmarks_list[4][0] * cam_width,
                  landmarks_list[4][1] * cam_height)
            p2 = (landmarks_list[8][0] * cam_width,
                  landmarks_list[8][1] * cam_height)

            dist = util.get_distance([p1, p2])

            current_time = time.time()
            gesture_detected = False

            if current_time - last_click_time > click_cooldown:

                if is_left_click(landmarks_list, dist):
                    mouse.click(Button.left, 1)
                    last_click_time = current_time
                    gesture_detected = True

                elif is_right_click(landmarks_list, dist):
                    mouse.click(Button.right, 1)
                    last_click_time = current_time
                    gesture_detected = True

                elif is_double_click(landmarks_list, dist):
                    pyautogui.doubleClick()
                    last_click_time = current_time
                    gesture_detected = True

                elif is_screenshot_gesture(dist):

                    if screenshot_timer is None:
                        screenshot_timer = current_time

                    elif current_time - screenshot_timer > screenshot_delay:
                        filename = time.strftime(
                            "screenshots/screenshot_%Y%m%d_%H%M%S.png"
                        )
                        pyautogui.screenshot(filename)
                        screenshot_timer = None
                        last_click_time = current_time
                        gesture_detected = True

                else:
                    screenshot_timer = None

            index_angle = util.get_angle(landmarks_list[5], landmarks_list[6], landmarks_list[8])
            middle_angle = util.get_angle(landmarks_list[9], landmarks_list[10], landmarks_list[12])
            ring_angle = util.get_angle(landmarks_list[13], landmarks_list[14], landmarks_list[16])
            pinky_angle = util.get_angle(landmarks_list[17], landmarks_list[18], landmarks_list[20])
            thumb_angle = util.get_angle(landmarks_list[1], landmarks_list[2], landmarks_list[4])

            movement_condition = (
                index_angle > 160 and
                middle_angle > 160 and
                ring_angle < 40 and
                pinky_angle < 60 and
                thumb_angle > 100
            )

            if not gesture_detected and movement_condition:
                move_mouse(index_tip)

        new_frame_time = time.time()
        time_diff = new_frame_time - prev_frame_time
        fps = 1 / time_diff if prev_frame_time != 0 and time_diff > 0 else 0
        prev_frame_time = new_frame_time

        cv2.putText(frame, f"FPS: {int(fps)}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

        cv2.imshow("AI Virtual Mouse", frame)
            
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    running = False


if __name__ == "__main__":
    main()