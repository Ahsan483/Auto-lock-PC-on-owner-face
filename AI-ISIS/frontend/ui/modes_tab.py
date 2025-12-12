from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QGroupBox
class ModesTab(QWidget):
    def __init__(self, app):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel('AI-ISIS MODES'))
        modes = [
            ('Security Mode', 'Face recognition + auto-lock + intruder detection'),
            ('Study Mode', 'Look up/down to scroll documents'),
            ('Presentation Mode', 'Look left/right to change slides\nDouble blink to click'),
        ]
        for title, desc in modes:
            box = QGroupBox(title)
            box.setStyleSheet('font-size: 20px; color: white; border: 2px solid #2563eb; border-radius: 16px;')
            vbox = QVBoxLayout(box)
            vbox.addWidget(QLabel(desc))
            layout.addWidget(box)
