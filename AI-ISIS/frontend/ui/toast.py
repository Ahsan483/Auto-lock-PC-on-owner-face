from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import QTimer, Qt

class Toast(QWidget):
    def __init__(self, title, message, type='info'):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        color = {'success': '#10b981', 'danger': '#ef4444', 'info': '#2563eb'}.get(type, '#2563eb')
        self.setStyleSheet(f'background: rgba(30,30,46,250); border-left: 8px solid {color}; border-radius: 20px; padding: 20px; color: white;')
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(f"<h2>{title}</h2>"))
        layout.addWidget(QLabel(f"<p style='font-size:16px'>{message}</p>"))
        screen = self.screen().size()
        self.setGeometry(screen.width() - 420, 100, 400, 140)
        self.show()
        QTimer.singleShot(3000, self.close)
