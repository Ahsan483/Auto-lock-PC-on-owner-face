#!/usr/bin/env python3
"""Test script to verify auto-lock functionality"""

import os
import sys
import time
import ctypes
import subprocess

print("=" * 60)
print("Testing Windows Lock Functionality")
print("=" * 60)

# Test 1: ctypes method
print("\n[TEST 1] Testing ctypes.windll.user32.LockWorkStation()...")
try:
    ctypes.windll.user32.LockWorkStation()
    print("✓ ctypes method returned successfully")
    print("  -> Check if your screen locked!")
    print("  -> If not locked, trying backup methods...")
except Exception as e:
    print(f"✗ ctypes method failed: {e}")

time.sleep(1)

# Test 2: rundll32 subprocess
print("\n[TEST 2] Testing rundll32.exe via subprocess...")
try:
    result = subprocess.run(['rundll32.exe', 'user32.dll,LockWorkStation'], 
                          timeout=2, capture_output=True)
    print(f"✓ rundll32 subprocess returned with code {result.returncode}")
    print("  -> Check if your screen locked!")
except Exception as e:
    print(f"✗ rundll32 subprocess failed: {e}")

time.sleep(1)

# Test 3: os.system method
print("\n[TEST 3] Testing rundll32.exe via os.system()...")
try:
    result = os.system('rundll32.exe user32.dll,LockWorkStation')
    print(f"✓ os.system returned with code {result}")
    print("  -> Check if your screen locked!")
except Exception as e:
    print(f"✗ os.system method failed: {e}")

print("\n" + "=" * 60)
print("Lock Test Complete")
print("=" * 60)
print("\nExpected Result: Your screen should be locked")
print("If screen is NOT locked, try these remedies:")
print("  1. Disable display timeout in Power Settings")
print("  2. Ensure no password required on wake")
print("  3. Run as Administrator")
print("=" * 60)
