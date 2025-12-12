class SecurityService:
    def __init__(self, db, monitor):
        self.db = db
        self.monitor = monitor

    def lock_now(self):
        self.monitor.lock()
        self.db.insert_log('Locked', '-', 'Locked')

    def unlock_now(self):
        self.monitor.unlock()
        self.db.insert_log('Unlocked', '-', 'Unlocked')
