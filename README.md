# AI-Based Virtual Mouse Using Hand Gesture Recognition

A touchless Human-Computer Interaction (HCI) application that lets users control the computer mouse using hand gestures captured through a webcam. The project uses **Python, OpenCV and MediaPipe** for real-time hand tracking, with PyAutoGUI and pynput for mouse actions.

## Overview

The application detects hand landmarks from a live webcam feed and interprets specific finger positions and angles as mouse commands. Users can move the cursor, perform clicks and capture screenshots without physically touching a mouse.

A desktop control window built with PyWebView provides Start, Stop and Exit controls.

# Youtube: https://youtu.be/25jiqJc_jMQ?si=XwzanfrToqgYVphY

## Features

- **Real-time hand tracking:** Detects and tracks one hand using MediaPipe Hands.
- **Cursor movement:** Moves the mouse pointer using the index-finger position.
- **Left click:** Recognizes a left-click finger gesture.
- **Right click:** Recognizes a right-click finger gesture.
- **Double click:** Recognizes a gesture with both the index and middle fingers bent.
- **Screenshot capture:** Captures a screenshot when the thumb and index finger remain close for a short duration.
- **Cursor smoothing:** Uses exponential moving average (EMA) smoothing and a small dead zone to reduce unwanted pointer movement.
- **Calibration:** Observes hand movement briefly before mapping hand coordinates to screen coordinates.
- **Desktop interface:** Provides Start, Stop and Exit controls through a PyWebView window.
- **Live feedback:** Displays hand landmarks and FPS in the OpenCV camera window.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| OpenCV | Webcam capture and image processing |
| MediaPipe | Hand landmark detection and tracking |
| PyAutoGUI | Cursor movement and screenshot capture |
| pynput | Mouse click control |
| PyWebView | Desktop GUI and Python-JavaScript integration |
| HTML, CSS, JavaScript | GUI design and interaction |

## Project Structure

```text
AI-Virtual-Mouse/
│
├── app.py          # Desktop GUI and application controls
├── main.py         # Hand tracking and virtual mouse logic
├── util.py         # Distance and angle calculation utilities
├── index.html      # GUI interface
├── app.spec        # PyInstaller build configuration
├── screenshots/   # Screenshots captured by the application
└── README.md       # Project documentation
```

> Keep the filenames and folder structure consistent with the imports and paths used in the source code.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Virtual-Mouse.git
cd AI-Virtual-Mouse
```

Replace the repository URL with your GitHub repository URL.

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install opencv-python mediapipe pyautogui pynput pywebview
```

If MediaPipe installation fails, check the Python version and MediaPipe compatibility. Use a supported Python version for the MediaPipe release you install.

### 4. Run the application

```bash
python app.py
```

The desktop control window will open.

## How to Use

1. Connect a webcam to your computer.
2. Run `app.py`.
3. Click **Start** in the application window.
4. Allow the application to access the webcam if prompted.
5. Place your hand in front of the camera.
6. Move your hand naturally to control the cursor after the brief calibration period.
7. Use the supported gestures to perform mouse actions.
8. Click **Stop** to stop camera tracking, or **Exit** to close the application.

Press `Q` in the OpenCV camera window to stop the camera loop.

## Gesture Controls

The following controls describe the gesture conditions implemented in the current source code.

| Action | Gesture condition |
|---|---|
| Move cursor | Index and middle fingers extended, ring and little fingers bent, and thumb angle above the configured threshold |
| Left click | Index finger bent, middle finger extended, and thumb-index distance greater than 40 pixels |
| Right click | Middle finger bent, index finger extended, and thumb-index distance greater than 40 pixels |
| Double click | Index and middle fingers bent, and thumb-index distance greater than 40 pixels |
| Screenshot | Keep the thumb and index fingertips closer than 30 pixels for approximately 0.3 seconds |

**Note:** Gesture recognition uses finger-joint angles and fingertip distance thresholds. Actual recognition may vary with camera position, lighting, hand orientation and distance from the webcam.

## Screenshots

Add screenshots of your application here to make the repository easier to understand.

For example:

```markdown
![Application Interface](screenshots/app-interface.png)
![Hand Tracking](screenshots/hand-tracking.png)
```

## Technical Details

- Webcam capture resolution is configured to **480 × 360**.
- The application processes a maximum of **one hand**.
- MediaPipe hand detection and tracking confidence are configured to **0.7**.
- Cursor calibration observes hand coordinates for approximately **2 seconds**.
- Cursor movement uses EMA smoothing with an alpha value of **0.042**.
- A **3-pixel dead zone** helps ignore small pointer movements.
- A click cooldown helps prevent repeated click actions.
- Captured screenshots are saved as timestamped PNG files in the `screenshots/` directory.

## Requirements

- Python with a compatible MediaPipe release
- Webcam
- Windows or another desktop environment supported by the required libraries
- Permission to access the webcam and control mouse input

## Limitations

- Performance depends on webcam quality, lighting and hand visibility.
- The current implementation tracks one hand at a time.
- Gesture detection may be less reliable when fingers overlap or the hand is outside the camera frame.
- The application requires a working webcam and a desktop environment.

## Future Improvements

- Add scrolling and drag-and-drop gestures.
- Improve gesture recognition in different lighting conditions.
- Add user-configurable gesture controls.
- Improve cursor calibration and movement responsiveness.
- Add support for multiple hands.
- Introduce a more detailed settings and status panel.

## Author

**Vignesh Damodhar**

B.Tech – Artificial Intelligence and Data Science

## License

This project is available for educational and personal use. Add a license file to the repository if you want to specify formal reuse and distribution terms.
