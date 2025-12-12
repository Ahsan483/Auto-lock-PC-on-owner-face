#!/usr/bin/env python3
"""
Quick troubleshooting script for AI-ISIS
Provides solutions to common problems
"""

import os
import sys

def check_camera():
    """Quick camera test"""
    try:
        import cv2
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            cap.release()
            if ret:
                return True, f"Camera working. Resolution: {frame.shape[1]}x{frame.shape[0]}"
            return False, "Camera opened but cannot read frames"
        return False, "Camera not found or in use by another application"
    except Exception as e:
        return False, str(e)

def check_model():
    """Check if face detection model exists"""
    model_path = 'AI-ISIS/models/shape_predictor_68_face_landmarks.dat'
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        return True, f"Model found ({size_mb:.1f} MB)"
    return False, "Model not found. Download with: python -c \"from backend.utils.model_downloader import download_model; download_model()\""

def check_packages():
    """Check if all required packages are installed"""
    packages = {
        'cv2': 'opencv-python',
        'numpy': 'numpy',
        'face_recognition': 'face-recognition',
        'dlib': 'dlib',
        'PyQt6': 'PyQt6',
        'scipy': 'scipy',
        'pyautogui': 'pyautogui'
    }
    
    missing = []
    for module, package in packages.items():
        try:
            __import__(module)
        except ImportError:
            missing.append(package)
    
    if missing:
        return False, f"Missing packages: {', '.join(missing)}\nInstall with: pip install {' '.join(missing)}"
    return True, "All packages installed"

def check_faces():
    """Check registered faces"""
    try:
        os.chdir('AI-ISIS')
        from backend.core.face_engine import FaceEngine
        fe = FaceEngine('models/shape_predictor_68_face_landmarks.dat')
        count = len(fe.known_faces)
        if count > 0:
            return True, f"Found {count} registered face(s): {', '.join(fe.known_faces.keys())}"
        return True, "No faces registered yet"
    except Exception as e:
        return False, f"Error checking faces: {str(e)[:100]}"

def fix_auto_lock():
    """Instructions for fixing auto-lock issues"""
    return """
AUTO-LOCK TROUBLESHOOTING:

1. Verify "Enable Auto Lock" button is toggled ON
   - Check the button color (should be green #10b981 when enabled)

2. Ensure camera is running
   - Click "Start Camera" button
   - Check that camera feed appears

3. Adjust timeout setting:
   - Default: 15 seconds
   - Edit: backend/core/camera_worker.py
   - Look for: self.auto_lock_timeout = 15

4. Test auto-lock:
   - Enable auto lock
   - Look at camera, then move away
   - Wait 15+ seconds
   - System should lock automatically

5. Check logs:
   - Go to Logs tab
   - Look for "Auto-Locked" or "No-Face-Timeout" events
"""

def fix_recognition():
    """Instructions for fixing face recognition"""
    return """
FACE RECOGNITION TROUBLESHOOTING:

1. Check registered faces:
   - Go to Users tab
   - Verify your face image appears
   - If not, register again: Dashboard -> Register Face

2. Improve recognition:
   - Good lighting is essential
   - Face should be 20-30cm from camera
   - Remove sunglasses/glasses
   - Look directly at camera

3. Re-register face:
   - Clear old registration: Users tab -> Delete
   - Re-register: Dashboard -> Register Face
   - Register from multiple angles for better results

4. Adjust sensitivity:
   - Edit: backend/core/face_engine.py
   - Look for: best_distance = 0.6
   - Lower values = stricter (e.g., 0.5)
   - Higher values = looser (e.g., 0.7)

5. Debug:
   - Run: python test.py
   - Check "Face Engine" section
"""

def fix_gesture():
    """Instructions for fixing gesture control"""
    return """
GESTURE CONTROL TROUBLESHOOTING:

1. Ensure correct mode:
   - Study Mode: Head up/down scrolls
   - Presentation Mode: Head left/right navigates

2. Check gesture sensitivity:
   - Edit: backend/core/gesture_controller.py
   - Adjust frame divisions: frame_width // 3 and 2 * frame_width // 3

3. Reduce jitter:
   - Default cooldown: 0.2 seconds (usually good)
   - Increase if still jittering: self.gesture_cooldown = 0.3

4. Scroll/Press sensitivity:
   - Edit scroll_amount: pyautogui.scroll(3)
   - Edit key repeat cooldown in gesture_cooldown
"""

def fix_crash():
    """Instructions for crash recovery"""
    return """
PROGRAM CRASH RECOVERY:

1. Check error logs:
   - Errors saved in: logs/security_logs.db
   - Open with SQLite browser

2. Common causes:
   - Missing model file
   - Camera disconnected
   - Out of memory
   - Missing Python packages

3. Quick fixes:
   - Restart application
   - Restart computer
   - Reinstall dependencies: pip install -r requirements.txt
   - Check camera connection

4. Run diagnostics:
   - python test.py
   - Fix any failed checks

5. Clean start:
   - Delete: logs/security_logs.db
   - Restart application
"""

def main():
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║        AI-ISIS TROUBLESHOOTING ASSISTANT               ║
    ║              Version 14.0                              ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    print("\n[*] Performing system checks...\n")
    
    checks = [
        ("Camera", check_camera),
        ("Model File", check_model),
        ("Packages", check_packages),
        ("Registered Faces", check_faces),
    ]
    
    issues = []
    
    for name, check_func in checks:
        try:
            success, message = check_func()
            status = "[+]" if success else "[-]"
            print(f"{status} {name}: {message}")
            if not success:
                issues.append((name, message))
        except Exception as e:
            print(f"[!] {name}: Error - {str(e)[:50]}")
            issues.append((name, str(e)))
    
    print("\n" + "="*60)
    
    if not issues:
        print("[+] All checks passed! System appears healthy.\n")
    else:
        print(f"[-] Found {len(issues)} issue(s). Select one for more details:\n")
        
        for i, (name, _) in enumerate(issues, 1):
            print(f"  {i}. {name}")
        
        print("\n  0. Show all solutions")
        print("  q. Quit")
        
        choice = input("\nEnter your choice: ").strip().lower()
        
        if choice == 'q':
            return
        elif choice == '0':
            print(fix_auto_lock())
            print(fix_recognition())
            print(fix_gesture())
            print(fix_crash())
        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(issues):
                issue_name = issues[idx][0]
                if "Auto-Lock" in issue_name or "auto_lock" in issues[idx][1]:
                    print(fix_auto_lock())
                elif "Face" in issue_name or "recognition" in issues[idx][1]:
                    print(fix_recognition())
                elif "Gesture" in issue_name:
                    print(fix_gesture())
                else:
                    print(fix_crash())
    
    print("\n" + "="*60)
    print("[*] For more help, see README.md or FIXES_SUMMARY.md")
    print("="*60)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Interrupted by user")
        sys.exit(0)