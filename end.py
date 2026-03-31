# -------------------- IMPORTS -------------------- #
import cv2
import mediapipe as mp
import serial
import time
import csv
import pygame
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import Canvas
import os
import pyttsx3
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# -------------------- ARDUINO SETUP -------------------- #
arduino = serial.Serial(port='COM4', baudrate=9600, timeout=1)
time.sleep(2)

# -------------------- MEDIAPIPE SETUP -------------------- #
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_drawing = mp.solutions.drawing_utils

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

# -------------------- SOUND SETUP -------------------- #
pygame.mixer.init()
sound_on = pygame.mixer.Sound("Iphone.wav")
sound_off = pygame.mixer.Sound("beep-329314.wav")

# -------------------- VOICE SETUP -------------------- #
engine = pyttsx3.init()
engine.setProperty('rate', 160)
engine.setProperty('volume', 1.0)

# -------------------- CSV SETUP -------------------- #
csv_path = 'gesture_log.csv'
if not os.path.exists(csv_path):
    with open(csv_path, 'w', newline='') as f:
        csv.writer(f).writerow(["Timestamp", "Gesture", "Fingers", "Posture"])

last_reset_time = datetime.now()
reset_interval = timedelta(hours=2)

# -------------------- TKINTER GUI -------------------- #
root = tk.Tk()
root.title("LED Dashboard")
canvas = Canvas(root, width=500, height=150, bg="black")
canvas.pack()

labels = ["Thumb", "Index", "Middle", "Ring", "Pinky"]
leds = [canvas.create_oval(20+i*90, 30, 70+i*90, 80, fill="grey") for i in range(5)]
for i, label in enumerate(labels):
    canvas.create_text(45+i*90, 90, text=label, fill="white")

led_state = [0]*5

def update_led(fingers):
    """Update LED colors in the Tkinter dashboard."""
    global led_state
    led_state = fingers.copy()
    for i, state in enumerate(led_state):
        color = "green" if state else "grey"
        canvas.itemconfig(leds[i], fill=color)
    root.update_idletasks()

# -------------------- HAND GESTURE FUNCTIONS -------------------- #
def detect_fingers(hand):
    tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky
    thumb = 4
    fingers = [0]*5

    if hand.landmark[thumb].x < hand.landmark[thumb-1].x:
        fingers[0] = 1
    for i, tip in enumerate(tips):
        if hand.landmark[tip].y < hand.landmark[tip-2].y:
            fingers[i+1] = 1
    return fingers

def get_gesture(fingers):
    if fingers == [0,0,0,0,0]: return "FIST"
    if fingers == [1,1,1,1,1]: return "PALM"
    if fingers == [1,0,0,0,0]: return "THUMBS UP"
    if fingers == [0,1,0,0,0]: return "ONE"
    if fingers == [0,1,1,0,0]: return "TWO"
    return "UNKNOWN"

# -------------------- POSTURE DETECTION -------------------- #
def detect_posture(landmarks, frame=None):
    if landmarks is None:
        return "No landmarks"

    left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value]
    right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value]
    left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP.value]
    right_hip = landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value]

    shoulder_y = (left_shoulder.y + right_shoulder.y) / 2
    hip_y = (left_hip.y + right_hip.y) / 2
    diff = hip_y - shoulder_y

    if diff > 0.2: return "Standing"
    elif 0.1 < diff <= 0.2: return "Sitting"
    elif diff <= 0.1: return "Sleeping"
    else: return "Unknown"

# -------------------- EMAIL FUNCTION -------------------- #
def send_email(subject, message):
    sender_email = "plamlightinfotarget@gmail.com"
    sender_password = "doxz bjfl ilsb tffp"  # Gmail App Password
    receiver_email = "ashwinsrinathdrive@gmail.com"

    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
        print("✅ Email sent successfully!")
    except Exception as e:
        print("❌ Error sending email:", e)

# -------------------- MAIN LOOP -------------------- #
cap = cv2.VideoCapture(0)
system_unlocked = False
last_gesture = None

try:
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.cvtColor(cv2.flip(frame, 1), cv2.COLOR_BGR2RGB)
        results_hands = hands.process(frame)
        results_pose = pose.process(frame)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        now = datetime.now()
        # Auto CSV reset every 2 hours
        if now - last_reset_time >= reset_interval:
            with open(csv_path, 'w', newline='') as f:
                csv.writer(f).writerow(["Timestamp", "Gesture", "Fingers", "Posture"])
            last_reset_time = now

        fingers = [0]*5
        gesture = "NONE"

        # ---------------- HAND DETECTION ---------------- #
        if results_hands.multi_hand_landmarks:
            for hand_landmarks in results_hands.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                fingers = detect_fingers(hand_landmarks)
                gesture = get_gesture(fingers)

                # ---------------- LOCK / UNLOCK ---------------- #
                if fingers == [1,1,1,0,1]:  # Unlock pattern
                    system_unlocked = True
                    engine.say("Password accepted. System unlocked.")
                    engine.runAndWait()
                    pygame.mixer.Sound.play(sound_on)
                    arduino.write(b'U\n')  # Send Unlock Signal

                elif fingers == [1,1,1,1,0]:  # Lock pattern
                    system_unlocked = False
                    engine.say("System locked.")
                    engine.runAndWait()
                    pygame.mixer.Sound.play(sound_off)
                    update_led([0,0,0,0,0])
                    arduino.write(b'L\n')  # Send Lock Signal

                # ---------------- EMAIL ALERT ---------------- #
                if gesture == "THUMBS UP":
                    send_email("Gesture Alert", "Thumb gesture detected - EMERGENCY DETECTED FROM CONTROL AREA")

                # ---------------- DATA LOGGING ---------------- #
                if system_unlocked:
                    arduino.write((''.join(map(str, fingers)) + '\n').encode())
                    update_led(fingers)

                    if gesture in ["FIST", "THUMBS UP"]:
                        with open(csv_path, 'a', newline='') as f:
                            csv.writer(f).writerow([
                                now.strftime("%Y-%m-%d %H:%M:%S"),
                                gesture, fingers,
                                detect_posture(results_pose.pose_landmarks.landmark if results_pose.pose_landmarks else None, frame)
                            ])
                else:
                    update_led([0,0,0,0,0])

                if gesture != last_gesture:
                    if gesture == "THUMBS UP": pygame.mixer.Sound.play(sound_on)
                    if gesture == "FIST": pygame.mixer.Sound.play(sound_off)
                    if gesture not in ["NONE", "UNKNOWN"]:
                        engine.say(f"Gesture detected: {gesture}")
                        engine.runAndWait()
                last_gesture = gesture

        # ---------------- POSTURE ---------------- #
        posture = detect_posture(results_pose.pose_landmarks.landmark if results_pose.pose_landmarks else None, frame)
        if posture not in ["Unknown", "No landmarks"]:
            engine.say(f"You are {posture.lower()}")
            engine.runAndWait()

        # ---------------- DISPLAY ---------------- #
        lock_status = "UNLOCKED" if system_unlocked else "LOCKED"
        color = (0,255,0) if system_unlocked else (0,0,255)
        cv2.putText(frame, f"Status: {lock_status}", (30,40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        cv2.putText(frame, f"Gesture: {gesture}", (30,90), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)
        cv2.putText(frame, f"Posture: {posture}", (30,140), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        cv2.imshow("Hand & Pose Tracking", frame)
        if cv2.waitKey(5) & 0xFF == 27: break

finally:
    cap.release()
    cv2.destroyAllWindows()
    arduino.close()
    if root.winfo_exists(): root.destroy()
