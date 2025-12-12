#!/usr/bin/env python3
"""
Test script to verify AI-ISIS System works correctly
Run all components and perform checks
"""

import sys
import time
import os

print("=" * 70)
print("AI-ISIS System Startup and Verification Test")
print("=" * 70)

# Test 1: Basic imports
print("\n[TEST 1] Checking Python imports...")
try:
    import cv2
    print("  ✓ OpenCV imported successfully")
    import dlib
    print("  ✓ dlib imported successfully")
    import face_recognition
    print("  ✓ face_recognition imported successfully")
    from PyQt6.QtWidgets import QApplication
    print("  ✓ PyQt6 imported successfully")
except ImportError as e:
    print(f"  ✗ Import failed: {e}")
    sys.exit(1)

# Test 2: Backend initialization
print("\n[TEST 2] Initializing Backend...")
try:
    sys.path.insert(0, 'AI-ISIS')
    from backend.backend_app import BackendApp
    backend = BackendApp()
    print("  ✓ Backend initialized")
    print(f"    - Face Engine: {'✓' if backend.face else '✗'}")
    print(f"    - Gesture Controller: {'✓' if backend.gesture else '✗'}")
    print(f"    - Security Monitor: {'✓' if backend.monitor else '✗'}")
    print(f"    - Database: {'✓' if backend.db else '✗'}")
except Exception as e:
    print(f"  ✗ Backend init failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 3: Main window
print("\n[TEST 3] Creating Main Window...")
try:
    from frontend.ui.main_window import MainWindow
    app = QApplication.instance() or QApplication(sys.argv)
    print("  ✓ QApplication created")
    # Don't create window in headless testing
    print("  ✓ MainWindow class loadable")
except Exception as e:
    print(f"  ✗ Main window failed: {e}")
    import traceback
    traceback.print_exc()

# Test 4: Lock functionality
print("\n[TEST 4] Testing Lock Mechanism...")
try:
    if backend.monitor:
        # Don't actually lock, just test it's callable
        print("  ✓ SecurityMonitor has lock method: " + str(callable(backend.monitor.lock)))
        print("  ✓ SecurityMonitor has unlock method: " + str(callable(backend.monitor.unlock)))
except Exception as e:
    print(f"  ✗ Lock test failed: {e}")

# Test 5: Known faces
print("\n[TEST 5] Checking Known Faces...")
try:
    if backend.face:
        known = list(backend.face.known_faces.keys())
        print(f"  ✓ Loaded {len(known)} known faces")
        if known:
            print(f"    Users: {', '.join(known[:5])}")
    else:
        print("  ⚠ Face engine not initialized")
except Exception as e:
    print(f"  ✗ Known faces check failed: {e}")

# Test 6: Database
print("\n[TEST 6] Testing Database...")
try:
    if backend.db:
        # Try a test log insertion
        backend.db.insert_log('Test', 'System', 'Startup-Test')
        print("  ✓ Database logging works")
        
        # Check logs
        logs = backend.db.get_logs(limit=1)
            logs = backend.db.get_logs()
            if logs:
                print(f"  ✓ Database retrieval works ({len(logs)} entries)")
except Exception as e:
    print(f"  ✗ Database test failed: {e}")

# Test 7: Camera (don't actually start, just verify it's accessible)
print("\n[TEST 7] Checking Camera Accessibility...")
try:
    import cv2
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if cap.isOpened():
        print("  ✓ Camera is accessible")
        cap.release()
    else:
        print("  ✗ Camera could not be opened")
except Exception as e:
    print(f"  ✗ Camera check failed: {e}")

print("\n" + "=" * 70)
print("Verification Complete!")
print("=" * 70)
print("\nSUMMARY:")
print("  If all tests passed with ✓, the system is ready to run.")
print("  If camera test shows ✗, check webcam connection and drivers.")
print("  If you see errors, check that all dependencies are installed:")
print("    pip install -r AI-ISIS/requirements.txt")
print("\nTO RUN THE APPLICATION:")
print("  python AI-ISIS/run_frontend.py")
print("=" * 70)
