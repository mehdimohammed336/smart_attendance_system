# FaceMark - Facial Recognition System

A real-time face recognition attendance system built with Python, OpenCV, and `face_recognition` (`dlib`). It identifies registered individuals from a live webcam feed and automatically logs their attendance once per day to a CSV file.

## Features

- **Real-Time Face Recognition:** Detects and recognizes faces from a live webcam stream (`src/final_system.py`).
- **Automated Daily Attendance Logging:** Records recognized individuals in `attendance.csv` with `name,HH:MM:SS,YYYY-MM-DD` format.
- **Duplicate Prevention & Cooldown:** Prevents logging the same person multiple times on the same date (case-insensitive) and applies a 10-second in-memory cooldown per person between checks.
- **Folder-Based Dataset:** Automatically loads known faces from `dataset/<person_name>/` subdirectories at startup.
- **Standalone Utility Scripts:** Includes separate scripts for testing the webcam, Haar cascade face detection, face encoding, face capture, and recognition without logging.

## Tech Stack

- **Python:** 3.10
- **Computer Vision & Face Recognition:** `opencv-python`, `face-recognition`, `face_recognition_models`, `dlib`
- **Utilities & Dependencies:** `numpy`, `pillow`, `cmake`, `click`, `colorama`

## Project Structure

```text
smart_attendance_system/
├── dataset/
│   └── <person_name>/
│       └── 0.jpg
├── src/
│   ├── camera.py                             # Webcam color & grayscale stream test
│   ├── capture_faces.py                      # Capture webcam frames ('s' to save, 'q' to quit)
│   ├── detection.py                          # Haar cascade face detection test
│   ├── encoding.py                           # Single-image face encoding test
│   ├── final_system.py                       # Main attendance system (recognition + CSV logging)
│   ├── haarcascade_frontalface_default.xml   # OpenCV Haar cascade classifier
│   └── recognition.py                        # Live face recognition without CSV logging
├── attendance.csv                            # Attendance log (generated at runtime, gitignored)
├── .gitignore
└── requirements.txt
```

## Setup & Installation

> **Note:** `dlib` requires CMake and a C++ compiler (such as Visual Studio Build Tools on Windows) if prebuilt wheels are not available for your Python version. Python 3.10 is recommended.

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd smart_attendance_system
   ```

2. **Create and activate a Python 3.10 virtual environment**

   On Windows (PowerShell):
   ```powershell
   py -3.10 -m venv venv310
   .\venv310\Scripts\Activate.ps1
   ```

   On Windows (Command Prompt):
   ```cmd
   py -3.10 -m venv venv310
   venv310\Scripts\activate.bat
   ```

   On macOS / Linux:
   ```bash
   python3.10 -m venv venv310
   source venv310/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Preparing the Dataset

Create one folder per person inside `dataset/` and place one or more clear face images inside each folder:

```text
dataset/
├── aditya/
│   └── 0.jpg
├── hamza/
│   └── 0.jpg
└── mehdi/
    └── 0.jpg
```

> **Important:** Every entry directly inside `dataset/` must be a person's subdirectory (do not leave loose image files directly in `dataset/`). If you use `src/capture_faces.py`, move the captured images into `dataset/<person_name>/` before running recognition.

## Usage

Always run scripts from the **project root directory** (`smart_attendance_system/`) so relative paths (`dataset`, `attendance.csv`, `src/haarcascade_frontalface_default.xml`) resolve correctly.

### Run the Smart Attendance System

```bash
python src/final_system.py
```

- A window titled **`Smart Attendance System`** will open showing the live webcam feed with bounding boxes and recognized names.
- Attendance is appended to `attendance.csv` as:
  ```csv
  mehdi,19:40:11,2026-04-09
  aditya,13:17:03,2026-04-10
  ```
- Press **`q`** to quit.

### Helper Scripts

| Script | Description | Command |
| :--- | :--- | :--- |
| `src/camera.py` | Test webcam access (color and grayscale windows) | `python src/camera.py` |
| `src/detection.py` | Test Haar cascade face detection | `python src/detection.py` |
| `src/capture_faces.py` | Capture images from webcam (`s` to save, `q` to quit) | `python src/capture_faces.py` |
| `src/encoding.py` | Test face encoding on `dataset/mehdi/0.jpg` | `python src/encoding.py` |
| `src/recognition.py` | Run live face recognition without logging attendance | `python src/recognition.py` |
