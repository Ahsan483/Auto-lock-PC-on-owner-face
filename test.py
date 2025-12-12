#!/usr/bin/env python3
"""
AI-ISIS Test Suite
Tests various components of the system
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

def test_imports():
    """Test that all required packages are installed"""
    print("\n" + "="*60)
    print("[*] Testing Imports")
    print("="*60)
    
    packages = [
        'cv2',
        'numpy',
        'face_recognition',
        'dlib',
        'PyQt6',
        'scipy',
        'pyautogui'
    ]
    
    all_ok = True
    for package in packages:
        try:
            __import__(package)
            print(f"[+] {package}: OK")
        except ImportError as e:
            print(f"[-] {package}: FAILED - {e}")
            all_ok = False
    
    return all_ok

def test_camera():
    """Test camera connection"""
    print("\n" + "="*60)
    print("[*] Testing Camera")
    print("="*60)
    
    try:
        import cv2
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            cap.release()
            if ret:
                print(f"[+] Camera: OK (Resolution: {frame.shape[1]}x{frame.shape[0]})")
                return True
            else:
                print("[-] Camera: Could not read frame")
                return False
        else:
            print("[-] Camera: Could not open camera")
            return False
    except Exception as e:
        print(f"[-] Camera: FAILED - {e}")
        return False

def test_model():
    """Test model file existence"""
    print("\n" + "="*60)
    print("[*] Testing Model File")
    print("="*60)
    
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'shape_predictor_68_face_landmarks.dat')
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        print(f"[+] Model: OK ({size_mb:.1f} MB)")
        return True
    else:
        print("[-] Model: NOT FOUND")
        print(f"    Expected location: {model_path}")
        print("    Download using: python -c \"from backend.utils.model_downloader import download_model; download_model()\"")
        return False

def test_face_engine():
    """Test face engine initialization"""
    print("\n" + "="*60)
    print("[*] Testing Face Engine")
    print("="*60)
    
    try:
        os.chdir(os.path.dirname(__file__))
        from backend.backend_app import BackendApp
        app = BackendApp()
        
        if app.face is not None:
            print("[+] Face Engine: OK")
            print(f"    Known faces: {len(app.face.known_faces)}")
            return True
        else:
            print("[-] Face Engine: Not initialized")
            return False
    except Exception as e:
        print(f"[-] Face Engine: FAILED - {e}")
        return False

def test_database():
    """Test database operations"""
    print("\n" + "="*60)
    print("[*] Testing Database")
    print("="*60)
    
    try:
        os.chdir(os.path.dirname(__file__))
        from backend.utils.database import Database
        
        db = Database(':memory:')  # Use in-memory database for testing
        db.insert_log('TEST', 'test_user', 'testing')
        logs = db.get_logs()
        
        if len(logs) > 0:
            print("[+] Database: OK")
            print(f"    Test log: {logs[0]}")
            return True
        else:
            print("[-] Database: Could not insert/retrieve logs")
            return False
    except Exception as e:
        print(f"[-] Database: FAILED - {e}")
        return False

def test_directories():
    """Test required directories"""
    print("\n" + "="*60)
    print("[*] Testing Directories")
    print("="*60)
    
    os.chdir(os.path.dirname(__file__))
    
    required_dirs = [
        'logs',
        'logs/intruders',
        'models',
        'models/known_faces',
        'models/face_images'
    ]
    
    all_ok = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"[+] {dir_path}: EXISTS")
        else:
            print(f"[-] {dir_path}: MISSING")
            all_ok = False
    
    return all_ok

def main():
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║         AI-ISIS SYSTEM DIAGNOSTIC TEST                ║
    ║              Version 14.0                              ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    tests = [
        ("Imports", test_imports),
        ("Directories", test_directories),
        ("Model File", test_model),
        ("Camera", test_camera),
        ("Face Engine", test_face_engine),
        ("Database", test_database),
    ]
    
    results = {}
    for name, test_func in tests:
        try:
            results[name] = test_func()
        except KeyboardInterrupt:
            print("\n[!] Test interrupted by user")
            break
        except Exception as e:
            print(f"[!] Unexpected error in {name}: {e}")
            results[name] = False
    
    # Summary
    print("\n" + "="*60)
    print("[*] TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for name, result in results.items():
        status = "[+] PASS" if result else "[-] FAIL"
        print(f"{status}: {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n[+] All tests passed! System is ready to use.")
        return True
    else:
        print("\n[-] Some tests failed. Please fix the issues above.")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)