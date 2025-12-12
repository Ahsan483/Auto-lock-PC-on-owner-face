from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTreeWidget, QTreeWidgetItem, QPushButton, QHBoxLayout

class LogsTab(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel('SECURITY LOGS'))

        self.log_tree = QTreeWidget()
        self.log_tree.setHeaderLabels(['Time', 'Event', 'User', 'Status'])
        self.log_tree.setColumnCount(4)
        layout.addWidget(self.log_tree)

        btn_layout = QHBoxLayout()
        refresh_btn = QPushButton('Refresh')
        refresh_btn.clicked.connect(self.refresh_logs)
        clear_btn = QPushButton('Clear Logs')
        clear_btn.clicked.connect(self.clear_logs)
        btn_layout.addWidget(refresh_btn)
        btn_layout.addWidget(clear_btn)
        layout.addLayout(btn_layout)

        self.refresh_logs()

    def refresh_logs(self):
        try:
            self.app.refresh_logs()
        except Exception:
            pass

    def clear_logs(self):
        try:
            self.app.clear_logs()
        except Exception:
            pass
