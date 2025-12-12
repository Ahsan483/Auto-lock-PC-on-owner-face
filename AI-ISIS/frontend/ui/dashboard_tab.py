from PyQt6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel, QPushButton, QGridLayout
from PyQt6.QtGui import QPixmap, QImage
import cv2
from PyQt6.QtCore import Qt

class DashboardTab(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        layout = QHBoxLayout(self)

        cam_frame = QFrame()
        cam_frame.setStyleSheet('background: black; border: 6px solid #2563eb; border-radius: 24px;')
        cam_layout = QVBoxLayout(cam_frame)
        self.camera_label = QLabel('Camera Offline')
        self.camera_label.setFixedSize(640, 480)
        self.camera_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_label.setStyleSheet('color: white; font-size: 32px;')
        cam_layout.addWidget(self.camera_label)
        layout.addWidget(cam_frame, 7)

        right = QVBoxLayout()
        right.setSpacing(20)

        # Status section
        status_row = QHBoxLayout()
        self.status_led = QLabel('●')
        self.status_led.setStyleSheet('color: #ef4444; font-size: 70px;')
        self.status_text = QLabel('Status: LOCKED | User: -')
        self.status_text.setStyleSheet('font-size: 30px; font-weight: bold; color: #ef4444;')
        status_row.addWidget(self.status_led)
        status_row.addWidget(self.status_text)
        right.addLayout(status_row)

        # Auto-lock button
        self.auto_lock_btn = QPushButton('ENABLE AUTO LOCK')
        self.auto_lock_btn.setCheckable(True)
        self.auto_lock_btn.setStyleSheet('background: #ef4444; padding: 25px; font-size: 22px; border-radius: 20px; color: white; font-weight: bold;')
        self.auto_lock_btn.clicked.connect(self.toggle_auto_lock)
        self.auto_lock_btn.setChecked(False)
        right.addWidget(self.auto_lock_btn)

        # Control buttons
        grid = QGridLayout()
        grid.setSpacing(15)
        
        buttons = [
            ('Start Camera', self.app.start_camera),
            ('Stop Camera', self.app.stop_camera),
            ('Lock Now', self.lock_now),
            ('Register Face', self.app.register_face),
        ]
        for i, (text, cmd) in enumerate(buttons):
            btn = QPushButton(text)
            btn.clicked.connect(cmd)
            btn.setStyleSheet('background: #2563eb; padding: 20px; font-size: 18px; border-radius: 16px; color: white; font-weight: bold;')
            grid.addWidget(btn, i//2, i%2)
        right.addLayout(grid)
        right.addStretch()
        
        layout.addLayout(right, 3)

    def toggle_auto_lock(self):
        """Toggle auto-lock feature"""
        try:
            is_enabled = self.auto_lock_btn.isChecked()
            self.app.auto_lock_enabled = is_enabled
            
            if is_enabled:
                # Auto-lock ENABLED - green button, security mode active
                self.auto_lock_btn.setStyleSheet('background: #10b981; padding: 25px; font-size: 22px; border-radius: 20px; color: white; font-weight: bold;')
                self.auto_lock_btn.setText('DISABLE AUTO LOCK')
                self.app.show_toast('Auto-Lock ENABLED', 'System will lock on intruder', 'success')
                self.app.db.insert_log('Security', 'Auto-Lock', 'ENABLED')
            else:
                # Auto-lock DISABLED - red button
                self.auto_lock_btn.setStyleSheet('background: #ef4444; padding: 25px; font-size: 22px; border-radius: 20px; color: white; font-weight: bold;')
                self.auto_lock_btn.setText('ENABLE AUTO LOCK')
                self.app.show_toast('Auto-Lock Disabled', 'Monitoring paused', 'danger')
                self.app.db.insert_log('Security', 'Auto-Lock', 'DISABLED')
            
        except Exception as e:
            self.auto_lock_btn.setChecked(not self.auto_lock_btn.isChecked())
            self.app.show_toast('Error', f'Auto-lock toggle failed: {str(e)[:50]}', 'danger')

    def lock_now(self):
        """Manually lock the system NOW"""
        try:
            if self.app.monitor is None:
                self.app.show_toast('Error', 'Monitor not initialized', 'danger')
                return
            
            success = self.app.monitor.lock()
            if success:
                self.app.db.insert_log('Locked', 'Manual', 'Button')
                self.app.show_toast('LOCKED', 'System locked now', 'danger')
                self.app.status_signal.emit('LOCKED', '#ef4444', '-')
            else:
                self.app.show_toast('Lock', 'Already locked', 'info')
        except Exception as e:
            self.app.show_toast('Error', f'Lock: {str(e)[:30]}', 'danger')
