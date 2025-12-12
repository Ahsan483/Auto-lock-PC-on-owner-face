from backend.utils.path_manager import ensure_directories
from backend.utils.model_downloader import download_model
from backend.utils.database import Database
from backend.core.face_engine import FaceEngine
from backend.core.gesture_controller import GestureController
from backend.core.security_monitor import SecurityMonitor
from backend.core.camera_worker import CameraWorker
import os

class BackendApp:
    def __init__(self):
        ensure_directories()
        
        # Get model path
        model_path = 'models/shape_predictor_68_face_landmarks.dat'
        
        # Try to download model if not present
        if not os.path.exists(model_path):
            try:
                model_path = download_model()
            except Exception as e:
                print(f"Warning: Model download failed: {e}")
                # Continue anyway, face engine will handle missing model
        
        # Initialize database first (no dependencies)
        self.db = Database()
        
        # Initialize components with error handling
        try:
            self.face = FaceEngine(model_path)
        except Exception as e:
            print(f"Warning: Face engine initialization failed: {e}")
            self.face = None
        
        try:
            self.gesture = GestureController(model_path)
        except Exception as e:
            print(f"Warning: Gesture controller initialization failed: {e}")
            self.gesture = None
        
        self.monitor = SecurityMonitor()
        self.camera_worker = None

    def start_headless(self):
        # Simple headless demo: capture one frame, list users and exit
        import cv2, time
        try:
            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            if not cap.isOpened():
                print('Error: Cannot open camera')
                return
            
            time.sleep(1)
            ret, frame = cap.read()
            if ret:
                print('Captured frame shape:', frame.shape)
            cap.release()
            
            if self.face:
                print('Registered users:', list(self.face.known_faces.keys()))
            else:
                print('Face engine not initialized')
        except Exception as e:
            print(f'Headless operation error: {e}')
