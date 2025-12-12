from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QTabWidget, QApplication, QInputDialog, QLineEdit, QMessageBox, QTreeWidgetItem
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt, QTimer, QThread
from backend.backend_app import BackendApp
from backend.core.camera_worker import CameraWorker
from frontend.ui.toast import Toast
from frontend.ui.dashboard_tab import DashboardTab
from frontend.ui.users_tab import UsersTab
from frontend.ui.logs_tab import LogsTab
from frontend.ui.modes_tab import ModesTab
import cv2, time, os
import threading

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('AI-ISIS SECURITY SYSTEM v14.0')
        self.setGeometry(100, 100, 1400, 900)
        self.setStyleSheet("background: #1e1e2e; color: #f8fafc; font-family: 'Segoe UI';")
        self.auto_lock_enabled = False
        self.current_mode = 'Security'
        self.camera_lock = threading.Lock()
        
        try:
            self.backend = BackendApp()
            self.face = self.backend.face
            self.monitor = self.backend.monitor
            self.gesture = self.backend.gesture
            self.db = self.backend.db
        except Exception as e:
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Critical)
            msg_box.setText('Initialization Error')
            msg_box.setInformativeText(f'Failed to initialize: {str(e)[:100]}')
            msg_box.exec()
            raise
        
        self.current_user = '-'
        self.worker = None
        self.init_ui()
        
        # Cleanup timer
        self.cleanup_timer = QTimer()
        self.cleanup_timer.timeout.connect(self.cleanup)
        self.cleanup_timer.start(5000)  # Every 5 seconds

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(20,20,20,20)
        header = QLabel('AI-ISIS SECURITY SYSTEM v14.0')
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet("font-size: 40px; font-weight: bold; color: #2563eb; background: #27272a; padding: 30px; border-radius: 24px;")
        layout.addWidget(header)
        tabs = QTabWidget()
        tabs.setStyleSheet("QTabBar::tab { padding: 15px; font-size: 16px; } QTabBar::tab:selected { background: #2563eb; }")
        self.dashboard = DashboardTab(self)
        tabs.addTab(self.dashboard, 'Dashboard')
        tabs.addTab(UsersTab(self), 'Users')
        tabs.addTab(LogsTab(self), 'Logs')
        tabs.addTab(ModesTab(self), 'Modes')
        layout.addWidget(tabs)

    def show_toast(self, title, message, type='info'):
        try:
            Toast(title, message, type)
        except Exception:
            pass

    def start_camera(self):
        try:
            with self.camera_lock:
                if self.worker is not None and self.worker.isRunning():
                    self.show_toast('Camera', 'Already running', 'info')
                    return
                
                if self.face is None:
                    self.show_toast('Error', 'Face engine not initialized', 'danger')
                    return
                
                self.show_toast('Starting Camera', 'Initializing...', 'info')
                self.worker = CameraWorker(self)
                self.worker.frame_signal.connect(self.update_camera)
                self.worker.status_signal.connect(self.update_status)
                self.worker.start()
                self.show_toast('Camera', 'Running', 'success')
        except Exception as e:
            self.show_toast('Error', f'Camera error: {str(e)[:50]}', 'danger')

    def stop_camera(self):
        try:
            with self.camera_lock:
                if self.worker is not None and self.worker.isRunning():
                    self.worker.stop()
                    self.worker.wait()
                    self.show_toast('Camera Stopped', 'Monitoring disabled', 'info')
        except Exception as e:
            self.show_toast('Error', f'Stop error: {str(e)[:50]}', 'danger')

    def register_face(self):
        password, ok = QInputDialog.getText(self, 'Admin Access', 'Enter password:', QLineEdit.EchoMode.Password)
        if ok and password == 'password123':
            name, ok = QInputDialog.getText(self, 'Register', 'Enter name:')
            if ok and name:
                if not name.strip():
                    self.show_toast('Error', 'Name cannot be empty', 'danger')
                    return
                
                if self.face is None:
                    self.show_toast('Error', 'Face engine not initialized', 'danger')
                    return
                
                self.show_toast('Registering...', 'Look at camera', 'info')
                cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
                time.sleep(2)
                ret, frame = cap.read()
                cap.release()
                if ret and self.face.register_face(name, frame):
                    self.show_toast('Success!', f'{name} registered', 'success')
                    self.db.insert_log('Registered', name, 'User')
                else:
                    self.show_toast('Failed', 'No face detected', 'danger')
        elif ok and password != 'password123':
            self.show_toast('Error', 'Invalid password', 'danger')

    def delete_user(self, name):
        if QMessageBox.question(self, 'Delete', f'Delete {name}?') == QMessageBox.StandardButton.Yes:
            try:
                os.remove(f'models/known_faces/{name}.npy')
            except Exception:
                pass
            img_path = f'models/face_images/{name}.jpg'
            if os.path.exists(img_path):
                os.remove(img_path)
            if self.face and name in self.face.known_faces:
                del self.face.known_faces[name]
            self.show_toast('Deleted', f'{name} removed', 'info')

    def refresh_logs(self):
        logs = self.db.get_logs()
        try:
            tab_widget = self.centralWidget().layout().itemAt(1).widget()
            for tab_index in range(tab_widget.count()):
                tab = tab_widget.widget(tab_index)
                try:
                    tree = tab.log_tree
                    tree.clear()
                    for log in logs:
                        QTreeWidgetItem(tree, list(log))
                except Exception:
                    pass
        except Exception:
            pass

    def clear_logs(self):
        if QMessageBox.question(self, 'Clear', 'Clear all logs?') == QMessageBox.StandardButton.Yes:
            self.db.clear_logs()
            self.refresh_logs()

    def update_camera(self, frame):
        try:
            if self.face is None:
                return
            
            if frame is None or frame.size == 0:
                return
            
            faces = self.face.detect_faces(frame)
            for (t, r, b, l) in faces:
                try:
                    recognized = self.face.recognize_face(frame)
                    color = (0,255,0) if recognized else (0,0,255)
                    cv2.rectangle(frame, (l,t), (r,b), color, 5)
                except Exception:
                    pass
            
            h, w, ch = frame.shape
            if h > 0 and w > 0:
                qimg = QImage(frame.data, w, h, ch*w, QImage.Format.Format_RGB888).rgbSwapped()
                pixmap = QPixmap.fromImage(qimg)
                if not pixmap.isNull():
                    self.dashboard.camera_label.setPixmap(pixmap)
        except Exception:
            pass

    def update_status(self, text, color, user):
        self.dashboard.status_text.setText(f'Status: {text} | User: {user}')
        self.dashboard.status_text.setStyleSheet(f'color: {color}; font-size: 32px;')
        self.dashboard.status_led.setStyleSheet(f'color: {color}; font-size: 80px;')
        self.current_user = user

    def cleanup(self):
        # Periodic cleanup of resources
        pass

    def closeEvent(self, event):
        self.cleanup_timer.stop()
        if self.worker.isRunning():
            self.worker.stop()
        event.accept()
