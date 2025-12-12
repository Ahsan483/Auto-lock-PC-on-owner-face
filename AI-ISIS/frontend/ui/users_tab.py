from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QScrollArea, QWidget as W, QGridLayout, QFrame, QHBoxLayout, QPushButton
from PyQt6.QtGui import QPixmap
import os
from PyQt6.QtCore import Qt

class UsersTab(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel('REGISTERED USERS'))
        
        scroll = QScrollArea()
        scroll_widget = W()
        scroll_layout = QGridLayout(scroll_widget)

        if self.app.face is None:
            layout.addWidget(QLabel('Face engine not initialized'))
            scroll.setWidget(scroll_widget)
            layout.addWidget(scroll)
            return

        row = 0
        known_faces = self.app.face.known_faces if self.app.face else {}
        
        if not known_faces:
            layout.addWidget(QLabel('No registered users'))
        
        for name in known_faces.keys():
            try:
                frame = QFrame()
                frame.setStyleSheet('background: #27272a; border-radius: 16px; padding: 10px;')
                hbox = QHBoxLayout(frame)
                img_path = f'models/face_images/{name}.jpg'
                if os.path.exists(img_path):
                    pixmap = QPixmap(img_path).scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatio)
                    img_label = QLabel()
                    img_label.setPixmap(pixmap)
                    hbox.addWidget(img_label)
                name_label = QLabel(name)
                name_label.setStyleSheet('font-size: 20px; color: white;')
                hbox.addWidget(name_label)
                hbox.addStretch()
                delete_btn = QPushButton('Delete')
                delete_btn.clicked.connect(lambda _, n=name: self.app.delete_user(n))
                delete_btn.setStyleSheet('background: #ef4444;')
                hbox.addWidget(delete_btn)
                scroll_layout.addWidget(frame, row, 0)
                row += 1
            except Exception:
                pass

        scroll.setWidget(scroll_widget)
        scroll.setWidgetResizable(True)
        layout.addWidget(scroll)
