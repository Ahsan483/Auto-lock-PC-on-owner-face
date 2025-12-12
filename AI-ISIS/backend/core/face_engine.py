import os, numpy as np, cv2, face_recognition, dlib
from scipy.spatial import distance as dist

class FaceEngine:
    def __init__(self, model_path):
        try:
            self.predictor = dlib.shape_predictor(model_path)
        except Exception as e:
            print(f"Warning: Could not load model from {model_path}: {e}")
            self.predictor = None
        
        self.known_faces = {}
        self.load_known_faces()

    def load_known_faces(self):
        path = 'models/known_faces'
        os.makedirs(path, exist_ok=True)
        try:
            for file in os.listdir(path):
                if file.endswith('.npy'):
                    try:
                        name = file[:-4]
                        self.known_faces[name] = np.load(os.path.join(path, file))
                    except Exception:
                        pass
        except Exception:
            pass

    def detect_faces(self, frame):
        try:
            if frame is None or frame.size == 0:
                return []
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            return face_recognition.face_locations(rgb)
        except Exception:
            return []

    def recognize_face(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        encodings = face_recognition.face_encodings(rgb)
        if not encodings or not self.known_faces:
            return None
        
        best_match = None
        best_distance = 0.6
        
        for encoding in encodings:
            known_faces_list = list(self.known_faces.values())
            distances = face_recognition.face_distance(known_faces_list, encoding)
            if len(distances) == 0:
                continue
            
            min_distance = np.min(distances)
            min_index = np.argmin(distances)
            
            if min_distance < best_distance:
                best_distance = min_distance
                best_match = list(self.known_faces.keys())[min_index]
        
        return best_match

    def register_face(self, name, frame):
        try:
            if frame is None or frame.size == 0:
                return False
            
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            encs = face_recognition.face_encodings(rgb)
            if not encs or len(encs) == 0:
                return False
            
            # Create directories if they don't exist
            os.makedirs('models/known_faces', exist_ok=True)
            os.makedirs('models/face_images', exist_ok=True)
            
            # Save encoding
            np.save(f'models/known_faces/{name}.npy', encs[0])
            self.known_faces[name] = encs[0]
            
            # Save image
            cv2.imwrite(f'models/face_images/{name}.jpg', frame)
            return True
        except Exception:
            return False

    def ear(self, eye):
        a = dist.euclidean(eye[1], eye[5])
        b = dist.euclidean(eye[2], eye[4])
        c = dist.euclidean(eye[0], eye[3])
        return (a + b) / (2.0 * c) if c > 0 else 0

    def detect_blink(self, frame):
        try:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.detect_faces(frame)
            if not faces or len(faces) == 0:
                return False
            
            t, r, b, l = faces[0]
            if t < 0 or l < 0 or r > frame.shape[1] or b > frame.shape[0]:
                return False
            
            rect = dlib.rectangle(l, t, r, b)
            shape = self.predictor(gray, rect)
            shape = np.array([(shape.part(i).x, shape.part(i).y) for i in range(68)])
            
            left_ear = self.ear(shape[36:42])
            right_ear = self.ear(shape[42:48])
            
            if left_ear <= 0 or right_ear <= 0:
                return False
            
            ear = (left_ear + right_ear) / 2.0
            return ear < 0.2
        except Exception:
            return False
