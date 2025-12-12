#!/usr/bin/env python3
"""
Setup script for AI-ISIS Security System
Installs dependencies and downloads required models
"""

import os
import sys
import subprocess

def run_command(cmd, description):
    """Run a command and report status"""
    print(f"\n{'='*60}")
    print(f"[*] {description}")
    print(f"{'='*60}")
    try:
        result = subprocess.run(cmd, shell=True, check=True)
        print(f"[+] {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[-] {description} - FAILED")
        return False

def main():
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║         AI-ISIS SECURITY SYSTEM SETUP                  ║
    ║              Version 14.0                              ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    # Change to AI-ISIS directory
    ai_isis_dir = os.path.join(os.path.dirname(__file__), 'AI-ISIS')
    os.chdir(ai_isis_dir)
    
    print(f"[*] Working directory: {os.getcwd()}")
    
    # Step 1: Create directories
    print("\n[*] Creating necessary directories...")
    os.makedirs('logs', exist_ok=True)
    os.makedirs('logs/intruders', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    os.makedirs('models/known_faces', exist_ok=True)
    os.makedirs('models/face_images', exist_ok=True)
    print("[+] Directories created")
    
    # Step 2: Install dependencies
    success = run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing Python dependencies"
    )
    
    if not success:
        print("\n[-] Failed to install dependencies")
        print("[*] Try installing manually: pip install -r requirements.txt")
        return False
    
    # Step 3: Download model
    print("\n[*] Checking for face detection model...")
    model_path = 'models/shape_predictor_68_face_landmarks.dat'
    
    if os.path.exists(model_path):
        print(f"[+] Model already exists at {model_path}")
    else:
        print("[*] Model not found. Download using:")
        print("    python -c \"from backend.utils.model_downloader import download_model; download_model()\"")
        print("[!] Note: Model download requires ~100MB and may take 1-2 minutes")
    
    print("\n" + "="*60)
    print("[+] Setup completed successfully!")
    print("="*60)
    print("\n[*] Next steps:")
    print("    1. Download the shape predictor model if not already done")
    print("    2. Run the application: python run_frontend.py")
    print("    3. Default admin password: password123")
    print("\n")
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)