# Hand Gesture Based Volume and Brightness Control 🎛️✋

This project allows users to control **system volume** and **screen brightness**
using **hand gestures** captured through a webcam.

It uses **MediaPipe** for hand tracking and **OpenCV** for real-time video processing.

---

## 🔹 Features

- ✋ Right Hand → Controls system **Volume**
- ✋ Left Hand → Controls screen **Brightness**
- 🤏 Pinch gesture → **Mute**
- 🎥 Real-time hand tracking
- 📊 Smooth UI with visual indicators
- ⚡ FPS display

---

## 🔹 Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- PyCAW (Windows Audio Control)
- Screen Brightness Control

---

## 🔹 How It Works

- The distance between **thumb tip and index finger tip** is calculated.
- Distance is mapped to:
  - Volume level (Right hand)
  - Brightness level (Left hand)
- Smoothing is applied to avoid sudden jumps.

---

## 🔹 Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/your-username/Hand-Gesture-Volume-Brightness-Control](https://github.com/Swarajroy2006/GestureControl).git
