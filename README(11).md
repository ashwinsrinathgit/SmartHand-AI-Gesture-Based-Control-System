# 🤖 SmartHand AI – Gesture-Based Control System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)
![Arduino](https://img.shields.io/badge/Arduino-UNO-00979D?logo=arduino)
![Platform](https://img.shields.io/badge/Platform-Windows-success)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)
![License](https://img.shields.io/badge/License-Educational-blue)

---

# 📌 Project Overview

SmartHand AI – Gesture-Based Control System is an Artificial Intelligence and Computer Vision based embedded system that enables users to interact with electronic devices using natural hand gestures instead of physical buttons or switches. The system captures live video from a webcam, detects hand landmarks using Google's MediaPipe framework, recognizes finger positions, classifies different gestures, and communicates with an Arduino UNO through serial communication to control external hardware in real time.

The project demonstrates how modern Computer Vision techniques can be integrated with Embedded Systems to create an intelligent Human-Computer Interaction (HCI) platform. Along with gesture recognition, the application provides posture detection, voice feedback, audio notifications, automatic email alerts, real-time LED visualization, and continuous gesture logging.

Unlike conventional gesture-controlled systems, SmartHand AI combines multiple technologies into a single application, making it suitable for educational purposes, research, IoT demonstrations, embedded system projects, and AI-based automation systems.

---

# 🎯 Objectives

The primary objective of this project is to develop a touchless interaction system capable of recognizing different hand gestures and translating them into hardware commands.

Major objectives include:

- Develop an intelligent gesture recognition system using Artificial Intelligence.
- Detect finger positions accurately using MediaPipe Hand Landmarks.
- Control LEDs connected to an Arduino UNO through serial communication.
- Implement a gesture-based lock and unlock security mechanism.
- Provide voice feedback for user interaction.
- Detect human posture using MediaPipe Pose.
- Generate automatic email alerts for emergency gestures.
- Maintain logs of detected gestures for future analysis.
- Display finger status using a graphical dashboard.
- Demonstrate the integration of Computer Vision and Embedded Systems.

---

# ⭐ Key Features

## Real-Time Hand Gesture Recognition

The system continuously captures frames from the webcam and processes them using MediaPipe Hands. Twenty-one hand landmarks are extracted from every detected hand, allowing accurate identification of finger positions and gesture classification.

---

## Finger Detection

Each finger is independently analyzed to determine whether it is open or closed. The detected finger states are converted into a binary representation, making it possible to identify various predefined gestures.

Example:

```
11111 → Palm

00000 → Fist

10000 → Thumbs Up

11101 → Unlock

11110 → Lock
```

---

## Gesture-Based Lock / Unlock System

A unique feature of the project is the gesture-based security mechanism.

When the predefined unlock gesture is detected, the application enables hardware control and announces that the system has been unlocked.

Similarly, when the lock gesture is detected, all LEDs are turned OFF, the dashboard resets, and the system ignores further commands until the unlock gesture is detected again.

---

## Arduino Hardware Control

Python communicates with an Arduino UNO using Serial Communication (PySerial).

Detected finger positions are converted into binary strings and transmitted through the USB serial port.

Example:

```
10110
```

Arduino receives the binary string and individually controls LEDs connected to each finger pin.

This demonstrates seamless integration between Artificial Intelligence software and embedded hardware.

---

## Live LED Dashboard

The project includes a graphical dashboard developed using Tkinter.

Each finger is represented using a circular LED.

Green LED:
Finger Open

Grey LED:
Finger Closed

The dashboard updates in real time, allowing users to monitor the recognized finger states even without observing the Arduino hardware.

---

## Human Posture Detection

The project also incorporates MediaPipe Pose to estimate the user's body posture.

Based on shoulder and hip landmarks, the system classifies posture into:

- Standing
- Sitting
- Sleeping

Detected posture is displayed on the video feed and announced through voice feedback.

---

## Voice Feedback

The application integrates Text-to-Speech using pyttsx3.

Whenever a gesture is detected, the system provides spoken feedback such as:

- Password accepted
- System unlocked
- System locked
- Gesture detected
- Standing
- Sitting
- Sleeping

This improves accessibility and user interaction.

---

## Audio Notifications

Different notification sounds are played whenever important events occur.

Examples include:

- Unlock sound
- Lock sound
- Gesture detection confirmation

The pygame mixer library is used for audio playback.

---

## Email Alert System

An emergency email notification is automatically sent whenever the predefined emergency gesture (Thumbs Up) is detected.

The system connects to Gmail SMTP Server and sends a customized alert message to the configured recipient.

This feature demonstrates integration between Artificial Intelligence applications and Internet-based communication systems.

---

## CSV Gesture Logging

Every detected gesture is stored inside

```
gesture_log.csv
```

Each record includes

- Timestamp
- Gesture Name
- Finger Pattern
- Detected Posture

The log file automatically resets every two hours to maintain manageable log sizes.

---

# 🛠 Technologies Used

## Programming Languages

- Python
- Arduino C++

Python is responsible for Artificial Intelligence, image processing, graphical user interface, serial communication, email handling, logging, and voice generation.

Arduino C++ controls the embedded hardware components connected to the microcontroller.

---

## Computer Vision Libraries

### OpenCV

OpenCV captures webcam frames, processes images, displays output windows, and performs image conversions required by MediaPipe.

### MediaPipe Hands

MediaPipe Hands detects twenty-one hand landmarks and tracks finger movements with high accuracy.

### MediaPipe Pose

MediaPipe Pose estimates body posture by detecting major body joints such as shoulders, hips, elbows, knees, and ankles.

---

## Python Libraries

PySerial

Provides serial communication between Python and Arduino.

Tkinter

Creates the graphical dashboard.

Pygame

Plays notification sounds.

pyttsx3

Generates offline Text-to-Speech announcements.

smtplib

Sends email notifications.

CSV

Stores gesture logs.

Datetime

Maintains timestamps and periodic log resets.

---

# 🔩 Hardware Components

- Arduino UNO
- USB Webcam
- Breadboard
- LEDs
- 220Ω Resistors
- USB Cable
- Computer running Python

---

# ⚙ Hardware Connections

| Arduino Pin | Component |
|--------------|------------|
| D13 | Status LED |
| D2 | Thumb LED |
| D3 | Index LED |
| D4 | Middle LED |
| D5 | Ring LED |
| D6 | Pinky LED |

---

# 📂 Repository Structure

```
SmartHand-AI-Gesture-Based-Control-System

│
├── ArduinoUnocode.ino
├── end.py
├── eye_state_cnn.h5
├── gesture_log.csv
├── Iphone.wav
├── Iphone - Ting_Message.mp3
├── beep-329314.wav
├── README.md
└── requirements.txt
```

---

# 🔄 Working Principle

1. Webcam captures live video.
2. OpenCV processes every frame.
3. MediaPipe detects hand landmarks.
4. Finger positions are analyzed.
5. Binary finger pattern is generated.
6. Gesture is classified.
7. Lock or Unlock gesture is verified.
8. Arduino receives commands through Serial Communication.
9. LEDs respond immediately.
10. Dashboard updates in real time.
11. Voice feedback is generated.
12. Audio notification is played.
13. Gesture information is logged.
14. Emergency gesture sends an email.
15. MediaPipe Pose simultaneously detects body posture.
16. Final output is displayed on the screen.

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/ashwinsrinathgit/SmartHand-AI-Gesture-Based-Control-System.git
```

Move into the project folder

```bash
cd SmartHand-AI-Gesture-Based-Control-System
```

Install dependencies

```bash
pip install opencv-python mediapipe pyserial pygame pyttsx3
```

Upload the Arduino sketch.

Update the COM port.

Run

```bash
python end.py
```

---

# 🎯 Applications

- Smart Home Automation
- Contactless Control Systems
- Human Computer Interaction
- Embedded Systems
- Robotics
- AI-Based Automation
- Assistive Technology
- Industrial Automation
- Educational Demonstrations
- Gesture-Based Security Systems

---

# 🚀 Future Enhancements

- ESP32 Wi-Fi Communication
- Mobile Application Support
- IoT Cloud Integration
- Multi-Hand Detection
- Custom Gesture Training
- Deep Learning Gesture Recognition
- Smart Home Appliance Control
- Robotic Arm Integration
- Smart Wheelchair Control
- Cloud-Based Analytics

---

# 👨‍💻 Author

**Ashwin S Srinath**

Electronics and Communication Engineering (ECE)

GitHub:
https://github.com/ashwinsrinathgit

---

# 📄 License

This project is developed for educational, research, and learning purposes.

You are free to use, modify, and improve this project with appropriate credit to the original author.

---

# 🙏 Acknowledgements

This project makes use of the following open-source technologies:

- OpenCV
- Google MediaPipe
- Arduino
- Python
- Tkinter
- PySerial
- Pygame
- pyttsx3

Special thanks to the open-source community for providing powerful tools and libraries that made this project possible.

---

# ⭐ Support

If you found this project useful, please consider giving this repository a ⭐ on GitHub.

Your support motivates future improvements and new open-source projects.
