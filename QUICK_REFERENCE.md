# AI-ISIS Quick Reference Guide

## 🚀 Quick Start

```bash
# Navigate to project
cd AI-ISIS_PROJECT

# Install dependencies
pip install -r AI-ISIS/requirements.txt

# Download model (first time only)
python -c "from backend.utils.model_downloader import download_model; download_model()"

# Run application
python AI-ISIS/run_frontend.py
```

## 🎮 Using the Application

### Dashboard Tab
| Button | Action |
|--------|--------|
| **Start Camera** | Begin face recognition |
| **Stop Camera** | Stop monitoring |
| **Lock Now** | Manually lock system |
| **Enable Auto Lock** | Toggle automatic locking |
| **Register Face** | Add new authorized user |

### Default Password
**password123**

### Status Indicator
- 🔴 **RED**: LOCKED (Secured)
- 🟢 **GREEN**: UNLOCKED (Face recognized)
- 🔴 **RED**: INTRUDER! (Unknown face)

## ⚙️ Configuration

Edit `AI-ISIS/config.ini` to customize:
- Auto-lock timeout
- Face recognition threshold
- Gesture control sensitivity
- UI colors and themes

## 🔧 Troubleshooting

### Quick Fixes

```bash
# Run system diagnostics
python test.py

# Interactive troubleshooting
python troubleshoot.py

# Automated setup
python setup.py
```

### Common Issues

| Issue | Solution |
|-------|----------|
| Camera won't open | Check camera driver, USB connection |
| Face not recognized | Better lighting, re-register, adjust threshold |
| Auto-lock not working | Enable toggle, check timeout setting |
| Program crashes | Run test.py, check logs/security_logs.db |
| Gesture jitter | Increase gesture_cooldown value |

## 📁 Important Files

| File | Purpose |
|------|---------|
| `config.ini` | Configuration settings |
| `logs/security_logs.db` | Audit logs |
| `models/known_faces/` | Face encodings |
| `models/face_images/` | User photos |
| `requirements.txt` | Python dependencies |

## 🔒 Security

### Default Settings (CHANGE IN PRODUCTION)
- Admin password: `password123` (line 111 in main_window.py)
- Database location: `logs/security_logs.db`
- Face data: `models/known_faces/`

### Recommended
1. Change admin password
2. Secure the models directory
3. Regular backup of logs database
4. Monitor for unauthorized access

## 📊 System Requirements

- **OS**: Windows 7+ (Linux/Mac partial support)
- **Python**: 3.8+
- **RAM**: 4GB minimum (8GB recommended)
- **Camera**: USB webcam or built-in
- **Disk**: 1GB free space

## 🎯 Features Overview

### Core Features
- ✅ Face recognition lock/unlock
- ✅ Auto-lock on no-face detection
- ✅ Intruder detection and logging
- ✅ User management

### Advanced Features
- ✅ Gesture control (Study/Presentation modes)
- ✅ Blink-based authentication
- ✅ Comprehensive audit logging
- ✅ Thread-safe operations

## 📝 Log Format

Events logged in `logs/security_logs.db`:
```
Time: 2025-12-12 14:30:45
Event: Unlocked
User: Ahsan
Status: Blink-Auth
```

## 🔄 Update/Reset

### Clear Logs
1. Go to Logs tab
2. Click "Clear Logs"
3. Confirm deletion

### Remove User
1. Go to Users tab
2. Click "Delete" next to user
3. Confirm removal

### Fresh Start
```bash
# Backup important files first!
# Then delete:
# - logs/security_logs.db
# - models/known_faces/
# - models/face_images/
# Restart application
```

## 🆘 Getting Help

### Available Resources
1. **README.md** - Full documentation
2. **FIXES_SUMMARY.md** - Technical details
3. **VERIFICATION_CHECKLIST.md** - System status
4. **test.py** - Run diagnostics
5. **troubleshoot.py** - Get solutions

### Running Diagnostics
```bash
python test.py  # Check all systems
```

## ⏱️ Timeouts & Settings

| Setting | Default | Min | Max |
|---------|---------|-----|-----|
| Auto-lock timeout | 15s | 10s | 300s |
| Unlock cooldown | 2s | 1s | 10s |
| Gesture cooldown | 0.2s | 0.1s | 1s |
| Recognition threshold | 0.6 | 0.4 | 0.8 |

## 🎨 UI Customization

Edit colors in `config.ini`:
```ini
[UI]
PRIMARY_COLOR = #2563eb
SUCCESS_COLOR = #10b981
DANGER_COLOR = #ef4444
BACKGROUND_COLOR = #1e1e2e
TEXT_COLOR = #f8fafc
```

## 📱 Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Alt+F4 | Close application |
| Esc | Emergency unlock attempt |
| Any gesture | Depends on mode |

## 🔍 Debug Mode

To enable detailed logging:
Edit `config.ini`:
```ini
[LOGGING]
LOG_LEVEL = DEBUG
```

## 🌍 System Modes

### Security Mode (Default)
- Face recognition + auto-lock + intruder detection

### Study Mode
- Head up/down scrolls documents
- Same security features

### Presentation Mode
- Head left/right navigates slides
- Same security features

## 💡 Best Practices

1. **Lighting**: Ensure good face lighting (not backlit)
2. **Distance**: Keep 20-30cm from camera
3. **Registration**: Register from multiple angles
4. **Maintenance**: Clean camera lens regularly
5. **Backup**: Backup logs database weekly
6. **Password**: Change default password immediately

## 🔐 Shutdown

Safe shutdown:
1. Click close button (X)
2. Application stops camera
3. Database closes gracefully
4. Resources released

## 📞 Emergency Contacts

If system freezes:
1. Press Alt+F4 to force close
2. Restart application
3. Check test.py results

## Version Info

- **Version**: 14.0
- **Last Updated**: December 12, 2025
- **Status**: Production Ready ✅

---

**For more detailed information, see README.md or FIXES_SUMMARY.md**