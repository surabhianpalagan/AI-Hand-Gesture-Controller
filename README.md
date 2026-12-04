# AI Hand Gesture Controller

## Overview
An AI-powered computer vision project that uses real-time hand gesture recognition to control five LEDs connected to an Arduino Uno.

## Technologies Used
- Python
- OpenCV
- MediaPipe
- Arduino Uno
- C++
- PySerial

## Features
- Real-time webcam hand tracking
- Detection of 21 hand landmarks
- Individual finger-state recognition
- Python-to-Arduino serial communication
- Gesture-based LED control

## How It Works
1. The webcam captures live video.
2. MediaPipe detects hand landmarks.
3. Python determines which fingers are extended.
4. A five-digit binary command is transmitted to the Arduino.
5. The Arduino controls the corresponding LEDs.

## Installation
Install the required Python libraries:

`pip install -r requirements.txt`

Connect the Arduino, upload the Arduino firmware, and configure the serial port in the Python script.

Run the application:

`python hand_tracking.py`

## Future Improvements
- Improve finger detection accuracy
- Reduce LED flickering
- Support multiple hands
- Improve gesture recognition at different angles
