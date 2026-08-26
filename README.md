# 👁️ AI Drowsiness Detection & Alert System

An AI-powered **real-time eye state and drowsiness detection system** using **YOLO** and a webcam.

The system detects whether a person's eyes are **open or closed** and can be used to identify potential drowsiness in real-time.

When prolonged eye closure is detected, the system automatically sends an alert through **WhatsApp using Twilio** and **NTFY**.

<div align="center">
<img src="images_videos/readme2.gif" width="600">
</div>


---

## 🚀 Project Overview

Drowsiness can significantly affect a person's attention and reaction time, particularly while driving.

This project uses computer vision and deep learning to monitor eye state and detect potential drowsiness.

The system can be applied to:

* 🚗 **Driver drowsiness monitoring**
* 📚 **Student attention/study monitoring**
* 🏭 **Worker/operator alertness monitoring**
* 🛡️ **Safety-critical human monitoring**

<div align="center">
<img src="images_videos/readme1.jpg" width="600">
</div>



### System Workflow

```text
                 ┌─────────────────────┐
                 │   Eye Image Dataset │
                 │                     │
                 │   Open / Closed     │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │    YOLO Training    │
                 │   Custom Dataset    │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │      best.pt        │
                 │   Trained YOLO      │
                 │       Model         │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │       Webcam        │
                 │   Live Video Feed   │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │   YOLO Inference    │
                 │ Open / Closed Eyes  │
                 └──────────┬──────────┘
                            │
                     Eyes Closed
                     for a duration
                            │
                 ┌──────────┴──────────┐
                 ▼                     ▼
          ┌──────────────┐      ┌──────────────┐
          │     NTFY     │      │    Twilio    │
          │ Notification │      │   WhatsApp   │
          └──────────────┘      └──────────────┘
```

---

## 🧠 AI Model

A custom YOLO model is trained to classify/detect two eye states and 2 facial states:

```text
OPEN_EYES
CLOSED_EYES

AWAKE
DROWSY
```

The trained model is then used for real-time webcam inference.

<div align="center">
<img src="images_videos/readme3.png" width="600">
</div>


### Training Pipeline

```text
Eye Images
     │
     ▼
Image Annotation
     │
     ▼
Open / Closed Classes
     │
     ▼
Train / Validation / Test
     │
     ▼
YOLO Model Training
     │
     ▼
Trained Model
     │
     ▼
best.pt
```

---

## 👁️ Eye State Detection

The webcam feed is processed frame-by-frame using the trained YOLO model.

The system identifies:

### 🟢 Open Eyes

```text
Eye State: OPEN
```

The person is considered alert.

### 🔴 Closed Eyes

```text
Eye State: CLOSED
```


### 🟢 Awake

```text
Facial State: Awake
```

### 🔴 Drowsy

```text
Facial State: Drowsy
```

If the eyes remain closed for a predefined duration or number of consecutive frames, the system can classify the event as potential drowsiness.
This consecutive-frame/duration check helps reduce false alerts caused by normal blinking.


---

## 📂 Project Structure

```text
ai-drowsiness-detection-whatsapp-ntfy-alert/
│
├── dataset/
│   ├── train/
│   │   ├── images/
│   │   └── labels/
│   │
│   ├── valid/
│   │   ├── images/
│   │   └── labels/
│   │
│   └── test/
│       ├── images/
│       └── labels/
│
├── drowsiness_detection.py
├── best.pt
├── requirements.txt
├── .gitignore
└── README.md
```

> The dataset folder structure is included for reference. The actual training, validation, and test images are excluded from the GitHub repository.

---

## 🛠️ Technologies Used

| Technology | Purpose                            |
| ---------- | ---------------------------------- |
| Python     | Main programming language          |
| YOLO       | Eye state detection                |
| OpenCV     | Webcam and image processing        |
| PyTorch    | Deep learning framework            |
| NTFY       | Instant notifications              |
| Twilio     | WhatsApp alerts                    |
| Roboflow   | Dataset preparation and annotation |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/PukyBots/ai-drowsiness-detection-whatsapp-ntfy-alert.git
cd ai-drowsiness-detection-whatsapp-ntfy-alert
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 📦 Requirements

Example `requirements.txt`:

```text
ultralytics
opencv-python
numpy
requests
twilio
python-dotenv
```

---

## 🎥 Real-Time Drowsiness Detection

Run:

```bash
python drowsiness_detection.py
```

The program will:

1. Open the webcam.
2. Capture live video frames.
3. Detect the person's eyes.
4. Determine whether the eyes are open or closed.
5. Monitor consecutive closed-eye frames.
6. Detect potential drowsiness.
7. Send an NTFY notification.
8. Send a WhatsApp alert using Twilio.

---

## 🚗 Application 1 — Driver Drowsiness Detection

The system can be used as a basic **driver monitoring system**.

```text
Driver
  │
  ▼
Webcam
  │
  ▼
Eye Detection
  │
  ├── Eyes OPEN ──────► Normal monitoring
  │
  └── Eyes CLOSED
          │
          ▼
   Continuous closure
          │
          ▼
   Drowsiness detected
          │
     ┌────┴────┐
     ▼         ▼
   NTFY     WhatsApp
```

A prolonged closed-eye state can indicate that the driver may be becoming drowsy.

### Example Alert

```text
🚨 DROWSINESS ALERT 🚨

The driver's eyes have remained closed for an extended period.

Please take immediate attention and consider taking a break.
```

---

## 📚 Application 2 — Student Study Monitoring

The same technology can be adapted for monitoring students during long study sessions.

The system can identify prolonged eye closure and provide a notification when potential tiredness is detected.

Example:

```text
Student
   │
   ▼
Webcam
   │
   ▼
Eye State Detection
   │
   ▼
Closed Eyes
   │
   ▼
Drowsiness / Fatigue Alert
   │
   ├──────────► NTFY
   │
   └──────────► WhatsApp
```

Example notification:

```text
📚 STUDY ALERT

The student appears to be experiencing prolonged eye closure.

Consider taking a short break.
```

---

## 🔔 NTFY Notifications

NTFY is used to send real-time notifications to a connected smartphone or desktop.

Example:

```text
⚠️ DROWSINESS DETECTED

Prolonged eye closure has been detected by the AI monitoring system.
```

The notification can be received remotely without continuously watching the webcam application.

---

## 📱 WhatsApp Alerts

The system can also send an alert through **WhatsApp using Twilio**.

Example:

```text
🚨 DROWSINESS ALERT 🚨

Potential drowsiness has been detected by the AI monitoring system.

Please check the person immediately.
```

This provides an additional remote alert mechanism for a caregiver, supervisor, or responsible person.

---

## ⏱️ Drowsiness Confirmation

A person's eyes naturally close during blinking, so detecting a single closed-eye frame should **not** immediately trigger an alarm.

The system can use consecutive frames or a time threshold:

```text
Eyes Closed
     │
     ▼
Frame 1 ──┐
Frame 2   │
Frame 3   │
Frame 4   ├──► Continuous closure
Frame 5   │
Frame 6 ──┘
     │
     ▼
Drowsiness Confirmed
     │
     ├──► NTFY Alert
     │
     └──► WhatsApp Alert
```

This approach helps reduce false alerts caused by normal blinking.

---

## 🔐 API Keys & Security

API credentials should **never be stored directly inside the Python source code**.

Use a `.env` file:

```env
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
TWILIO_WHATSAPP_TO=whatsapp:+91XXXXXXXXXX

NTFY_TOPIC=your_ntfy_topic
```

The `.env` file must be added to `.gitignore`:

```gitignore
.env
.env.*
```

### ⚠️ Never upload

```text
.env
Twilio Auth Token
Twilio Account SID
Private phone numbers
API keys
Passwords
```

---

## 📁 Dataset

The YOLO model is trained using an eye-state dataset containing:

```text
Open Eyes
Closed Eyes
```

The dataset is separated into:

```text
train/
valid/
test/
```

### Training Dataset

Used to train the YOLO model.

### Validation Dataset

Used to monitor model performance during training.

### Test Dataset

Used to evaluate the trained model on unseen images.

The actual images are **not included in this GitHub repository**.

---

## 🎯 Key Features

* ✅ AI-based eye state detection
* ✅ Open/closed eye detection
* ✅ Custom YOLO-trained model
* ✅ Real-time webcam monitoring
* ✅ Consecutive-frame drowsiness detection
* ✅ Driver drowsiness monitoring
* ✅ Student study monitoring
* ✅ NTFY notifications
* ✅ WhatsApp alerts
* ✅ Twilio integration
* ✅ Environment-variable-based API security

---

## 🔮 Future Improvements

Possible improvements include:

* 🚗 Integration with vehicle systems
* 🔊 Audible buzzer/alarm
* 📷 IP/CCTV camera support
* 📸 Send captured frame with alert
* 🧠 Facial landmark-based eye aspect ratio
* 😴 Yawning detection
* 🧍 Head-pose estimation
* 📊 Drowsiness monitoring dashboard
* ☁️ Cloud-based monitoring
* 📱 Mobile application
* 🚘 Integration with ADAS systems
* 📈 Long-term fatigue analysis

---

## ⚠️ Disclaimer

This project is intended as an **AI/computer-vision demonstration and research project**.

It should not be considered a certified safety system or the sole method for determining whether a person is fit to drive. Real-world driver monitoring systems require additional validation, testing, and safety measures.

---

## 👨‍💻 Author

**Pulkit Garg**

Robotics & AI Engineer

This project demonstrates the application of **computer vision, deep learning, and real-time notification systems for drowsiness and alertness monitoring**.
