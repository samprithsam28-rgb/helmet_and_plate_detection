<p align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=220&section=header&text=Helmet%20and%20Number%20Plate%20Detection&fontSize=40&fontColor=ffffff&animation=fadeIn&fontAlignY=35"/>

</p>
<p align="center">

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=28&duration=3000&pause=1000&color=00F7FF&center=true&vCenter=true&width=800&lines=AI+Helmet+Detection;Number+Plate+Recognition;Computer+Vision+Project;YOLO+Object+Detection;Deep+Learning+Traffic+Monitoring"/>

</p>
<h1 align="center">
🏍️ Helmet and Number Plate Detection System
</h1>

<p align="center">
AI Powered Computer Vision System for Detecting Helmet Violations
</p>
📊 Project Stats
<p align="center"> <img src="https://img.shields.io/badge/Python-3.8-blue?style=for-the-badge&logo=python"> <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv"> <img src="https://img.shields.io/badge/YOLO-Object%20Detection-yellow?style=for-the-badge"> <img src="https://img.shields.io/badge/AI-Deep%20Learning-purple?style=for-the-badge"> <img src="https://img.shields.io/github/stars/YOUR_USERNAME/YOUR_REPO?style=for-the-badge"> </p>
🎬 Demo Video
▶ Full Demo

https://youtu.be/9sEW9wm4Y6Q

⚡ Short Demo

https://www.youtube.com/shorts/hUqM-ttvtKg

📌 Project Overview

The Helmet and Number Plate Detection System is a Computer Vision AI project designed to improve road safety monitoring.

The system automatically:

✔ Detects motorcycles
✔ Detects riders
✔ Detects helmet usage
✔ Identifies helmet violations
✔ Extracts vehicle number plates

This system can be integrated with traffic cameras for automated law enforcement.

🎯 Objectives

✔ Detect motorcycles and riders
✔ Identify helmet usage
✔ Detect number plates
✔ Automatically identify violations
✔ Improve road safety monitoring

✨ Key Features
Feature	Description
🚀 Real-time detection	Detect helmets instantly
🚀 Plate recognition	Extract vehicle numbers
🚀 Video processing	Works with video/webcam
🚀 Violation detection	Identify rule violations
🚀 AI monitoring	Smart traffic monitoring
🧠 System Workflow

##Project Output
** Helmet Detection

<img width="900" src="https://github.com/user-attachments/assets/efc7098e-eba2-49f7-a2c2-f563c6998149"/> <img width="900" src="https://github.com/user-attachments/assets/83bf468b-40a2-4324-b0f5-702b1392242a"/>

✔ The system detects riders wearing helmets.

❌ No Helmet Detection

<img width="900" src="https://github.com/user-attachments/assets/e71acde1-2ed6-4d68-be01-86466fc5880f"/> <img width="900" src="https://github.com/user-attachments/assets/91712950-5633-46f8-b490-1095582c5197"/>

⚠ If a rider is not wearing a helmet, the system flags a violation.

🔎 Number Plate Detection

<img width="600" src="https://github.com/user-attachments/assets/9375ba82-c76c-421c-a8cc-8f1ec33b4598"/>

The system extracts vehicle number plates for violation tracking.

⚙️ How the System Works

1️⃣ Input image/video is captured
2️⃣ YOLO model detects motorcycles and riders
3️⃣ Helmet detection model verifies helmet presence
4️⃣ If helmet is missing → violation triggered
5️⃣ Number plate detection identifies vehicle plate

🛠️ Tech Stack
Technology	Usage
Python	Programming Language
YOLO	Object Detection
OpenCV	Image Processing
NumPy	Data Handling
Deep Learning	Helmet Detection
Computer Vision	Traffic Monitoring
📂 Project Structure
Helmet-Detection-System
│
├── dataset
│   ├── images
│   ├── labels
│
├── models
│   ├── helmet_model.pt
│   ├── yolov8_model.pt
│
├── output
│   ├── detected_images
│   ├── violation_results
│
├── main.py
├── detect.py
├── requirements.txt
└── README.md


⚙️ Installation
Clone the repository
git clone https://github.com/samprithsam28-rgb/helmet_and_plate_detection.git
Navigate to project
cd helmet-detection
Install dependencies
pip install -r requirements.txt
▶ Run the Project
Run with webcam
python main.py
Run with image
python detect.py --image test.jpg


📊 Detection Pipeline

Input Video
      ↓
YOLO Object Detection
      ↓
Helmet Classification
      ↓
Violation Detection
      ↓
Number Plate Detection
      ↓
Output Result


# 🧠 AI System Architecture

```mermaid
flowchart LR

A[📹 Traffic Camera / Video Input] --> B[🖼 Frame Extraction]

B --> C[🤖 YOLO Object Detection]

C --> D[🏍 Motorcycle Detection]

C --> E[👤 Rider Detection]

E --> F[🪖 Helmet Detection]

F --> G{Helmet Present?}

G -->|Yes| H[✔ Safe Rider]

G -->|No| I[🚨 Violation Detected]

I --> J[🔎 Number Plate Detection]

J --> K[📄 Violation Record]

K --> L[📊 Monitoring System]
```

🌟 Future Improvements

🔹 Automatic traffic fine system
🔹 OCR number plate reading
🔹 Cloud violation database
🔹 Integration with smart city cameras
🔹 Mobile dashboard for police monitoring

📈 GitHub Stats

<p align="center"> <img src="https://github-readme-stats.vercel.app/api?username=samprithsam28-rgb&show_icons=true&theme=tokyonight"> <img src="https://github-readme-streak-stats.herokuapp.com/?user=samprithsam28-rgb&theme=tokyonight"> </p>
👨‍💻 Author

 Samprith N S

AI | Machine Learning | Computer Vision
GitHub: 
 https://github.com/samprithsam28-rgb
