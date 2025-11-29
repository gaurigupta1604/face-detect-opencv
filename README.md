# Face Detect (OpenCV)

Lightweight real-time face detection using OpenCV's Haar cascade. This small demo opens your webcam, detects faces, draws bounding boxes, and labels detected faces.

## Repository contents

- `facedetect.py` — main demo script that reads from your default webcam and performs face detection.
- `haarcascade_frontalface_default.xml` — Haar cascade model (from OpenCV) used by the script.
- `requirements.txt` — Python dependencies.

## Quick start

1. Create a Python 3.8+ virtual environment (recommended):

	python3 -m venv .venv
	source .venv/bin/activate

2. Install dependencies:

	pip install -r requirements.txt

3. Run the demo:

	python facedetect.py

Press `q` in the video window to quit.

## How it works (short)

The script uses OpenCV's CascadeClassifier with the bundled `haarcascade_frontalface_default.xml`. On each webcam frame it:

- converts the frame to grayscale
- runs `detectMultiScale` to find faces
- draws a green rectangle around each face
- writes a hard-coded label "Danica" above each detected face (you can change/remove this)

Key parts of `facedetect.py` you may want to change:

- Scale and neighbors used for detection: `face_cascade.detectMultiScale(gray, 1.5, 3)` — try lower/higher values (e.g. 1.1, 4) if too many/too few detections.
- The label text `"Danica"` written by `cv2.putText` — replace with dynamic text or remove.

## Optional improvements

- Add argument parsing (argparse) to allow selecting camera index, cascade file path, scaleFactor, minNeighbors, label text, and output recording path.
- Use dlib or a pretrained deep-learning face detector for higher accuracy and fewer false positives.
- Add face tracking (e.g., SORT, CSRT) to maintain IDs across frames.

## Troubleshooting

- "Camera not found" or black window: ensure no other app is using the webcam and that the correct camera index is used. In `facedetect.py` change `VideoCapture(0)` to `VideoCapture(1)` or another index.
- "ImportError: cv2" after installing: verify you're using the same Python interpreter where `opencv-python` was installed (activate the virtualenv first).
- False positives / missed faces: tune `scaleFactor` (lower->more detections) and `minNeighbors` (higher->fewer detections).

## Privacy and safety

This demo runs locally and uses your webcam. No images or video frames are sent anywhere by default. If you add recording or remote upload features, make sure to handle consent and data storage responsibly.

## License

This repository doesn't include an explicit license. If you want to publish or share it, add a `LICENSE` file (e.g., MIT) so others know how they may use the code.

## Contact

If you want help improving the demo (CLI flags, recording, face tracking, or using a DL detector), open an issue or share details and I can help implement features.

## What the program does

This project is a simple, self-contained demo that:

- Opens a connection to your system's default webcam.
- Reads frames in real-time from the camera.
- Converts each frame to grayscale and runs OpenCV's Haar cascade detector to find faces.
- Draws a green bounding box around each detected face and overlays the label "Danica" above each box (this is a placeholder label in the script).
- Displays the live video with overlays in a window titled "Face detection".
- Exits when you press the `q` key.

The program is intended as a quick starting point to explore live face detection and to be extended for more advanced tasks (attendance, recording, face recognition, analytics, etc.).

## Use cases

This lightweight demo can be used for:

- Learning and experimenting with computer vision basics and OpenCV's face detection API.
- Prototyping small local tools such as a proof-of-concept attendance marker (needs additional logic to map faces to IDs).
- Demonstrating live webcam processing in workshops, tutorials, or classroom settings.
- Rapidly testing camera availability, frame capture latency, and basic detection parameters before integrating a more advanced model.

Note: For production use (security, attendance, or identification), replace the Haar cascade with a modern deep-learning detector and add consent, logging, and secure storage practices.