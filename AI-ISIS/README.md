🚀 AI-ISIS: Smart Face Recognition & Unauthorized Access Detection System

AI-ISIS is an AI-powered security system that uses face recognition, automatic threat detection, and a GUI dashboard to monitor users and detect unauthorized persons.
The project is built with:

Python

OpenCV

face_recognition

FastAPI (Backend API)

PyQt6 (Frontend UI)

This system can register users, store their face embeddings, scan live webcam feed, and instantly detect unknown or flagged users.

📁 Project Structure
AI-ISIS/
│
├── backend/
│   ├── api/
│   │   ├── main.py
│   │   ├── face_api.py
│   │   └── auth.py
│   ├── services/
│   │   ├── face_service.py
│   │   └── storage_service.py
│   ├── ml/
│   │   ├── face_embedder.py
│   │   └── utils.py
│   ├── data/
│   │   ├── images/
│   │   └── embeddings.pkl
│   ├── run_backend.py
│
├── frontend/
│   ├── ui/
│   │   ├── main_window.py
│   │   ├── users_tab.py
│   │   ├── detection_tab.py
│   │   └── styles.qss
│   ├── assets/
│   │   └── user_photos/
│   ├── run_frontend.py
│
├── README.md
└── requirements.txt

✨ Features
✔ Face Registration

Capture and store new user faces with generated 128-D embeddings.

✔ Live Face Recognition

Real-time webcam scanning using OpenCV.

✔ Unknown/Threat Detection

Alerts the system when an unauthorized person appears.

✔ GUI Dashboard

PyQt6 interface showing users, logs, detections, and analytics.

✔ FastAPI Backend

Handles embeddings, user management, and recognition API calls.

🛠 Installation
1️⃣ Install Python 3.10 – 3.11

(Recommended: Python 3.10 for face_recognition compatibility)

2️⃣ Install Required Libraries

Run:

pip install -r requirements.txt


If dlib fails:
Use prebuilt wheel (Windows):

pip install cmake
pip install dlib-19.22.99-cp310-cp310-win_amd64.whl

▶️ How to Run the Project
1️⃣ Start Backend API
python run_backend.py


If successful you will see:

Captured frame shape: (480, 640, 3)
Registered users: ['ahsan1', 'ali', ...]


Backend runs webcam + model + API server.

2️⃣ Start Frontend UI

Run:

python run_frontend.py


You will see the GUI with:

Users Tab

Live Detection Tab

System Logs

Settings

3️⃣ Register a New User

Inside the GUI:

Go to Users Tab

Click Register User

Enter username

Capture face (webcam opens)

Save → user appears in list

4️⃣ Live Recognition

Open Detection Tab

Click Start Camera

System will display:

Green box → Registered user

Red box → Unknown / Unauthorized

Auto alert stored in logs

🧪 Testing

To verify everything:

✔ Backend Test
python backend/api/test_api.py

✔ Camera Check
python backend/services/test_camera.py

✔ Embedding Check
python backend/ml/test_embedding.py