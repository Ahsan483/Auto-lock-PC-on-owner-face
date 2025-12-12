import os, ctypes, pyautogui, threading
import time
import subprocess

class SecurityMonitor:
    def __init__(self):
        self.locked = True
        self.lock = threading.Lock()
        self.last_lock_time = 0
        self.lock_cooldown = 1  # second

    def lock(self):
        with self.lock:
            current_time = time.time()
            if current_time - self.last_lock_time < self.lock_cooldown:
                return False  # Already locked recently
            
            try:
                if os.name == 'nt':
                    # Use rundll32 to lock the workstation (more reliable)
                    try:
                        ctypes.windll.user32.LockWorkStation()
                        self.locked = True
                        self.last_lock_time = current_time
                        return True
                    except Exception as e1:
                        print(f"LockWorkStation failed: {e1}")
                        # Try alternative method
                        try:
                            subprocess.run(['rundll32.exe', 'user32.dll,LockWorkStation'], 
                                         check=False, timeout=2)
                            self.locked = True
                            self.last_lock_time = current_time
                            return True
                        except Exception as e2:
                            print(f"rundll32 failed: {e2}")
                            # Try third method
                            try:
                                os.system('rundll32.exe user32.dll,LockWorkStation')
                                self.locked = True
                                self.last_lock_time = current_time
                                return True
                            except Exception as e3:
                                print(f"os.system failed: {e3}")
                                return False
            except Exception as e:
                print(f"Lock error: {e}")
                return False

    def unlock(self):
        try:
            with self.lock:
                # Press ESC to attempt unlock
                pyautogui.press('esc')
                time.sleep(0.5)
                self.locked = False
                return True
        except Exception as e:
            print(f"Unlock error: {e}")
            return False

    def intruder_detected(self, frame):
        try:
            import cv2
            import os as os_module
            import time as time_module
            os_module.makedirs('logs/intruders', exist_ok=True)
            path = f"logs/intruders/{int(time_module.time())}.jpg"
            cv2.imwrite(path, frame)
        except Exception:
            pass
