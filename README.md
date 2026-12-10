# Driver Drowsiness Detection System

## Project Overview

The Driver Drowsiness Detection System is a Raspberry Pi-based computer vision project designed to monitor driver alertness using a camera and real-time image processing.

The system uses OpenCV to detect the driver's face and eyes. When eyes are not detected for a predefined number of consecutive frames, the system generates a visual warning to indicate possible drowsiness.

The objective is to improve driver awareness and demonstrate how embedded systems and computer vision can be combined for safety applications.

## Objectives

- Monitor driver alertness in real time.
- Detect the driver's face and eyes using computer vision.
- Identify possible drowsiness based on consecutive frames without detected eyes.
- Generate a visual warning when a possible drowsiness condition is detected.
- Explore integration with vehicle control and obstacle detection systems.

## Hardware Requirements

| Component | Purpose |
|---|---|
| Raspberry Pi 3B+ | Main processing unit |
| Raspberry Pi Camera | Image acquisition |
| L298N Motor Driver | DC motor control in the extended prototype |
| DC Motors | Vehicle movement demonstration |
| HC-SR04 Ultrasonic Sensor | Obstacle detection in the extended prototype |

## Software Requirements

- Python 3
- OpenCV
- Picamera2
- Raspberry Pi OS

## Working Principle

1. The Raspberry Pi camera captures continuous video frames.
2. OpenCV converts the captured frames into grayscale images.
3. Haar Cascade classifiers identify the driver's face and eyes.
4. The system monitors consecutive frames in which eyes are not detected.
5. When the predefined threshold is reached, a visual warning is displayed.
6. The monitoring process continues until the user exits the application.

## System Architecture

Camera Input → Image Processing → Face Detection → Eye Detection → Drowsiness Monitoring → Visual Alert

## Project Structure

```text
driver-drowsiness-detection/
│
├── images/
│   ├── project_setup.jpg
│   ├── hardware.jpg
│   └── detection_output.jpg
│
├── main.py
├── README.md
└── requirements.txt
```

## Installation

Install the required packages:

```bash
sudo apt update
sudo apt install python3-opencv python3-picamera2
```

## Execution

Run the application on Raspberry Pi:

```bash
python3 main.py
```

Press `Q` to stop the application.

## Technologies Used

- Raspberry Pi 3B+
- Python
- OpenCV
- Computer Vision
- Picamera2
- Embedded Systems

## Future Improvements

- Integration of a physical buzzer alert.
- Bluetooth-based vehicle control.
- Ultrasonic obstacle detection.
- Telegram-based alert notifications.
- Web-based monitoring dashboard.
- Improved eye-closure detection using facial landmarks.

## Applications

- Driver safety monitoring.
- Intelligent transportation systems.
- Embedded computer vision applications.
- Automotive safety prototypes.

## Project Status

Phase 1: Camera-based face and eye detection with visual warning.

Additional hardware and communication features are part of the extended project development and should be documented separately after verification.

---

**Developed as an Embedded Systems and Computer Vision Project.**
