from PyQt6.QtCore import QThread, pyqtSignal
import cv2, time, numpy as np
import threading

class CameraWorker(QThread):
    frame_signal = pyqtSignal(object)
    status_signal = pyqtSignal(str, str, str)

    def __init__(self, app):
        super().__init__()
        self.app = app
        self.running = False
        self.lock = threading.Lock()
        self.last_face_time = time.time()
        self.last_unlock_time = 0
        self.last_intruder_time = 0
        self.auto_lock_timeout = 15
        self.intruder_cooldown = 5
        self.unlock_cooldown = 2
        self.frame_skip = 0  # Skip frames to improve responsiveness

    def run(self):
        self.running = True
        cap = None
        frame_count = 0
        
        try:
            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            if not cap.isOpened():
                print('Camera: Failed to open')
                return
            
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            cap.set(cv2.CAP_PROP_FPS, 30)
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Use single buffer to prevent lag
            
            self.last_face_time = time.time()

            while self.running:
                ret, frame = cap.read()
                if not ret or frame is None:
                    continue
                
                frame_count += 1
                
                # Skip frames every 3 frames to maintain UI responsiveness
                if frame_count % 3 != 0:
                    self.frame_signal.emit(frame)
                    continue

                try:
                    # Get current time
                    current_time = time.time()
                    
                    # Only process if face engine exists
                    if self.app.face is None:
                        self.frame_signal.emit(frame)
                        continue
                    
                    # Detect faces
                    faces = self.app.face.detect_faces(frame)
                    user = '-'
                    
                    if faces and len(faces) > 0:
                        self.last_face_time = current_time
                        
                        # Recognize face
                        recognized = self.app.face.recognize_face(frame)
                        user = recognized if recognized else 'Unknown'

                        # Handle known user with blink detection
                        if user != 'Unknown':
                            try:
                                blink_detected = self.app.face.detect_blink(frame)
                                if blink_detected and self.app.auto_lock_enabled:
                                    # Check cooldown
                                    if current_time - self.last_unlock_time > self.unlock_cooldown:
                                        if self.app.monitor and self.app.monitor.locked:
                                            self.app.monitor.unlock()
                                            self.last_unlock_time = current_time
                                            self.app.db.insert_log('Unlocked', user, 'Blink-Auth')
                                            self.app.show_toast('Unlocked', f'Welcome, {user}!', 'success')
                                            self.status_signal.emit('UNLOCKED', '#10b981', user)
                                        else:
                                            self.status_signal.emit('UNLOCKED', '#10b981', user)
                            except Exception:
                                pass
                        
                        # Handle unknown user
                        elif self.app.auto_lock_enabled:
                            if current_time - self.last_intruder_time > self.intruder_cooldown:
                                try:
                                    self.app.monitor.intruder_detected(frame)
                                except Exception:
                                    pass
                                self.app.db.insert_log('Intruder', 'Unknown', 'Intruder Alert')
                                self.app.show_toast('Intruder!', 'Unknown face detected', 'danger')
                                self.status_signal.emit('INTRUDER!', '#ef4444', 'Unknown')
                                self.last_intruder_time = current_time
                        
                        # Apply gesture controls
                        if self.app.current_mode == 'Study' and user != 'Unknown':
                            try:
                                if self.app.gesture:
                                    self.app.gesture.auto_scroll(frame)
                            except Exception:
                                pass
                        elif self.app.current_mode == 'Presentation' and user != 'Unknown':
                            try:
                                if self.app.gesture:
                                    self.app.gesture.presentation_control(frame)
                            except Exception:
                                pass
                    
                    else:
                        # No faces detected - trigger auto-lock after timeout
                        if self.app.auto_lock_enabled and self.app.monitor:
                            time_since_face = current_time - self.last_face_time
                            if time_since_face > self.auto_lock_timeout and not self.app.monitor.locked:
                                try:
                                    self.app.monitor.lock()
                                    self.app.db.insert_log('Auto-Locked', '-', 'No-Face-Timeout')
                                    self.app.show_toast('Locked', f'No face for {self.auto_lock_timeout}s', 'danger')
                                    self.status_signal.emit('LOCKED', '#ef4444', '-')
                                except Exception as e:
                                    print(f'Auto-lock error: {e}')

                    # Emit frame for display
                    self.frame_signal.emit(frame)
                    
                    # Very minimal sleep to prevent CPU spinning
                    time.sleep(0.01)
                    
                except Exception as e:
                    print(f'Frame processing error: {e}')
                    self.frame_signal.emit(frame)
                    continue

        except Exception as e:
            print(f'Camera error: {e}')
        finally:
            if cap is not None:
                cap.release()
            self.running = False

    def stop(self):
        self.running = False
        # Wait with timeout
        if not self.wait(3000):
            print('Camera worker did not stop, terminating')
            self.terminate()
            self.wait(1000)
