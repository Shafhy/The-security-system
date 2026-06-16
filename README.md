# 🔐 Embedded Security System with Face Recognition

A smart embedded security system that combines **computer vision**, **face recognition**, and **hardware control** to grant or deny access based on identity verification. The system detects persons via YOLOv8, recognizes their faces, and sends signals to an Arduino that controls a door relay, electric relay, LCD display, and buzzer.


## 🧠 Overview

This project implements a real-time embedded security system using an **ESP32-CAM** for video streaming, a **Python backend** for AI-powered face recognition, and an **Arduino** microcontroller for hardware actuation. When a person is detected, their face is checked against a database of authorized individuals. The result triggers physical responses — unlocking a door for authorized users or activating an electric deterrent for unauthorized ones.

---

## ✨ Features

### 🤖 AI & Computer Vision
- **Person Detection** using YOLOv8 object detection model
- **Face Recognition** to identify and classify individuals
- **Real-time video stream** processing from ESP32-CAM
- **Authorized / Unauthorized** classification with high accuracy

### 🔒 Security & Access Control
- **Automatic door unlocking** for authorized personnel (5-second access window)
- **Electric relay activation** as a deterrent for unauthorized access
- **Serial communication** between Python and Arduino for reliable signaling
- **Auto-reset** to standby mode after each detection event

### 📟 User Interface (LCD)
- Real-time status display on **16x2 LCD screen**
- Displays system states: `Initializing`, `Waiting for Detection`, `AUTHORIZED FACE`, `UNAUTHORIZED`
- Warning message sequence before electric relay triggers

### 🔔 Audio Feedback
- **Buzzer alert** sounds on authorized access confirmation
- 1-second tone at 1000Hz for clear audio notification

### ⚙️ Hardware Actuation
- **Relay 1 (Door)** — Unlocks door for 5 seconds on authorized access
- **Relay 2 (Electric)** — Activates for 3 seconds on unauthorized access
- All relays auto-reset to safe LOW state after actuation

---

## 🏗️ System Architecture

```
ESP32-CAM  ──(WiFi Stream)──▶  Python Script (PC)
                                      │
                          YOLOv8 Person Detection
                          Face Recognition Engine
                                      │
                          Serial: "AUTHORIZED" / "UNAUTHORIZED"
                                      │
                               Arduino Uno/Mega
                              ┌───────┼───────┐
                              ▼       ▼       ▼
                           Door   Electric  Buzzer
                           Relay   Relay    + LCD
                          (Pin 8) (Pin 9)  (A0 + 2,3,4,5,11,12)
```

---

## 🛒 Hardware Components

| Component | Quantity | Purpose |
|-----------|----------|---------|
| ESP32-CAM (OV2640) | 1 | Video streaming |
| Arduino Uno / Mega | 1 | Hardware control |
| 16x2 LCD Display | 1 | Status display |
| 5V Relay Module | 2 | Door & electric control |
| Passive Buzzer | 1 | Audio feedback |
| FTDI Programmer | 1 | Upload code to ESP32-CAM |
| Jumper Wires | — | Connections |
| USB Cables | 2 | Power & serial communication |


## 🔌 Pin Configuration

| Pin | Component | Function |
|-----|-----------|----------|
| Pin 2 | LCD | Data bit 4 |
| Pin 3 | LCD | Data bit 5 |
| Pin 4 | LCD | Data bit 6 |
| Pin 5 | LCD | Data bit 7 |
| Pin 11 | LCD | Enable |
| Pin 12 | LCD | RS |
| Pin 8 | Relay #1 | Door lock control |
| Pin 9 | Relay #2 | Electric deterrent |
| Pin A0 | Buzzer | Audio alert |

---

## ⚙️ How It Works

1. **System boots** → LCD shows `Initializing` then `Waiting for Detection`
2. **ESP32-CAM** streams live video over WiFi to the Python script
3. **YOLOv8** detects if a person is present in the frame
4. **Face recognition** identifies the detected person against the authorized database
5. **Python sends** `"AUTHORIZED"` or `"UNAUTHORIZED"` over Serial to Arduino
6. **If AUTHORIZED:**
   - LCD displays `AUTHORIZED FACE`
   - Door relay activates for **5 seconds**
   - Buzzer sounds for **1 second**
   - System resets to standby
7. **If UNAUTHORIZED:**
   - LCD warns: `LOOK OUT WE WILL ELECTRIC! THE DOOR !!`
   - Electric relay activates for **3 seconds**
   - System resets to standby

---


## 🖥️ Usage

1. Connect Arduino to PC via USB
2. Power on ESP32-CAM
3. Run the Python detection script:
```bash
python main.py
```
4. System will begin monitoring — LCD will show live status
5. Monitor serial output:
```bash
arduino-cli monitor -p /dev/ttyUSB0 --config baudrate=115200
```

---

## 📁 Project Structure

```
The security system/
│
├── Arduino_Code/
│   └── Arduino_Code.ino       # Arduino firmware (LCD, relays, buzzer)
│
├── Python_Script/
│   ├── main.py                # Main detection & recognition script
│   ├── authorized_faces/      # Database of authorized face images
│   └── requirements.txt       # Python dependencies
│
└── README.md
```

NOTE:
You shoud take photoes for authorized faces and put them into the authorized_faces.jpg
