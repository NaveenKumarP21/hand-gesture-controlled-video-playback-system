# 🖐️ Hand Gesture Controlled Video Playback System

## 🏆 Winner – Software Project Expo 2024–25

An AI-powered computer vision application that enables users to control video playback and system volume using real-time hand gestures.

The system uses a webcam to detect hand movements and converts them into media control commands, providing a touch-free and intuitive user experience.

---

## ✨ Features

🎥 Real-time hand tracking using MediaPipe

✋ Play video using open palm gesture

✊ Pause video using closed fist gesture

🔊 Control system volume using thumb and index finger distance

📷 Live webcam-based gesture recognition

⚡ Real-time FPS (Frames Per Second) display

🖥️ Always-on-top application window

🎯 Smooth and responsive gesture detection

---

## 🛠️ Technologies Used

- Python 3.8
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI
- PyCaw
- comtypes
- pywin32

---

## 📂 Project Structure

```text
Hand-Gesture-Controlled-Video-Playback-System/
│
├── assets/
│   ├── fist-pause.png
│   ├── open-palm-play.png
│   ├── project-demo.mp4
│   ├── volume-control.png
│   ├── webcam-interface.png
│   └── winner-certificate.jpg
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

### 1. Clone Repository

git clone https://github.com/NaveenKumarP21/Hand-Gesture-Controlled-Video-Playback-System.git

### 2. Navigate to Project Folder

cd Hand-Gesture-Controlled-Video-Playback-System

### 3. Install Dependencies

pip install -r requirements.txt

### 4. Run Application

python main.py

---

## 🎮 Gesture Controls

✋ Open Palm → Play Video

✊ Closed Fist → Pause Video

🤏 Thumb + Index Finger Distance → Control System Volume

---

## 💡 How It Works

1. Webcam captures live video frames.
2. MediaPipe detects and tracks hand landmarks.
3. The system identifies predefined hand gestures.
4. Recognized gestures are converted into media control commands.
5. PyAutoGUI controls video playback.
6. PyCaw adjusts the system volume.

---

## 📸 Screenshots

### 1. Webcam Interface

![Webcam Interface](assets/webcam-interface.png)

---

### 2. Open Palm – Play Gesture

![Open Palm Play](assets/open-palm-play.png)

---

### 3. Closed Fist – Pause Gesture

![Fist Pause](assets/fist-pause.png)

---

### 4. Volume Control

![Volume Control](assets/volume-control.png)

---

## 🚀 Future Enhancements

- Next and previous video controls
- Brightness adjustment using gestures
- Custom gesture mapping
- Support for multiple media players
- Cross-platform compatibility
- Voice and gesture hybrid control

---

## 📌 Requirements

- Python 3.8
- Windows Operating System
- Webcam
- Media Player (VLC recommended)

---

## 🏆 Achievement

🥇 **Winner – Software Project Expo 2024–25**

This project was recognized as the **Winner** at the **Software Project Expo 2024–25** for implementing an innovative AI-powered touch-free media control system using computer vision.

![Winner Certificate](assets/winner-certificate.jpg)

---

## 👨‍💻 Author

Naveen Kumar P

Computer Science Engineering Student

Passionate about Artificial Intelligence, Computer Vision, and Software Development.

---

## 📄 License

This project is intended for educational and portfolio purposes.