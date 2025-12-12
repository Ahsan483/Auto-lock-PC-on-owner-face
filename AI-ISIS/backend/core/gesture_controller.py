import dlib, cv2, numpy as np, pyautogui
import time

class GestureController:
    def __init__(self, model_path):
        self.predictor = dlib.shape_predictor(model_path)
        self.detector = dlib.get_frontal_face_detector()
        self.last_gesture_time = 0
        self.gesture_cooldown = 0.2  # seconds

    def presentation_control(self, frame):
        try:
            current_time = time.time()
            if current_time - self.last_gesture_time < self.gesture_cooldown:
                return
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.detector(gray)
            if not faces or len(faces) == 0:
                return
            
            shape = self.predictor(gray, faces[0])
            shape = np.array([(shape.part(i).x, shape.part(i).y) for i in range(68)])
            
            nose = shape[30]
            frame_width = frame.shape[1]
            
            # Left third - previous slide
            if nose[0] < frame_width // 3:
                pyautogui.press('left')
                self.last_gesture_time = current_time
            # Right third - next slide
            elif nose[0] > 2 * frame_width // 3:
                pyautogui.press('right')
                self.last_gesture_time = current_time
        except Exception:
            pass

    def auto_scroll(self, frame):
        try:
            current_time = time.time()
            if current_time - self.last_gesture_time < self.gesture_cooldown:
                return
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.detector(gray)
            if not faces or len(faces) == 0:
                return
            
            shape = self.predictor(gray, faces[0])
            shape = np.array([(shape.part(i).x, shape.part(i).y) for i in range(68)])
            
            nose = shape[30]
            frame_height = frame.shape[0]
            
            # Upper third - scroll up
            if nose[1] < frame_height // 3:
                pyautogui.scroll(3)
                self.last_gesture_time = current_time
            # Lower third - scroll down
            elif nose[1] > 2 * frame_height // 3:
                pyautogui.scroll(-3)
                self.last_gesture_time = current_time
        except Exception:
            pass
