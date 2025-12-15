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
   git clone https://github.com/Swarajroy2006/GestureControl.git 
   ```
2. Install Dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Program:
   ```bash
   python main.py
   ```

## 🔹 🎮 Controls
| Gesture              | Action                         |
| -------------------- | ------------------------------ |
| 🤏 Right Hand Pinch  | Mute Volume                    |
| ↔️ Right Hand Spread | Increase / Decrease Volume     |
| ↔️ Left Hand Spread  | Increase / Decrease Brightness |
| `Q` Key              | Exit Program                   |

## 🖥️ Platform Support

* ✔ Windows (Recommended)
* ⚠ Brightness control may not work on some external monitors
## 📁 Project Structure
```bash
GestureFlow/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 📸 Live Screenshot

![Live Screenshot](Screenshot.png)

---

## 👤 Author

**Swaraj Roy**  
BCA Student | Computer Vision & AI Enthusiast

- 🌐 Website: [swaraj.ai.in](https://swaraj.ai.in)
- 💻 GitHub: [@Swarajroy2006](https://github.com/Swarajroy2006)

---

## 🌟 Future Enhancements

- [ ] Cross-platform support (Linux & macOS)
- [ ] Custom gesture mapping interface
- [ ] GUI-based calibration tool
- [ ] Gesture-based media playback controls
- [ ] Multi-hand gesture recognition

---

## ⭐ Support

If you find this project helpful, please consider giving it a ⭐ on GitHub!  
Your support motivates further development and improvements.

---

## 📄 License

This project is open source and available under the MIT License.


---

**Made with ❤️ by Swaraj Roy**