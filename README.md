# AI-ISIS Security System v14.0

A comprehensive face recognition-based security system with intelligent gesture control and auto-lock capabilities.

## Features

### Core Security Features
- **Face Recognition**: Real-time face detection and recognition with high accuracy
- **Auto-Lock**: Automatically locks the system when no authorized face is detected
- **Intruder Detection**: Alerts and logs unrecognized faces
- **Face Registration**: Easy user registration with face capture
- **Security Logging**: Comprehensive audit trail of all events

### Advanced Features
- **Gesture Control**: 
  - Study Mode: Look up/down to scroll through documents
  - Presentation Mode: Look left/right to navigate slides
- **Blink Authentication**: Blink detection for enhanced security
- **Configurable Timeouts**: Customize auto-lock timing (default: 15 seconds)
- **Thread-Safe Operations**: Safe concurrent access to resources

## System Requirements

- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Webcam**: USB webcam or built-in camera
- **OS**: Windows 7 or higher (primary), Linux/Mac (partial support)

## Installation

### Step 1: Install Dependencies

```bash
cd AI-ISIS
pip install -r requirements.txt
```

### Step 2: Download Face Detection Model

The system requires the dlib shape predictor model (100MB):

```bash
python -c "from backend.utils.model_downloader import download_model; download_model()"
```

Alternatively, manually download from:
[dlib-models](https://github.com/davisking/dlib-models/blob/master/shape_predictor_68_face_landmarks.dat.bz2)

Place the extracted file at: `models/shape_predictor_68_face_landmarks.dat`

### Step 3: Run the Application

```bash
python run_frontend.py
```

Or use the setup script:
```bash
python setup.py
```

## Usage Guide

### Dashboard Tab
- **Start Camera**: Begin face recognition monitoring
- **Stop Camera**: Stop monitoring
- **Lock Now**: Manually lock the system
- **Enable Auto Lock**: Toggle automatic locking when no face detected
- **Register Face**: Add new authorized user

### Users Tab
- View all registered users with profile images
- Delete users (removes face data)

### Logs Tab
- View security audit trail
- Timestamps for all unlock/lock events
- Intruder detection records
- Refresh or clear logs

### Modes Tab
- **Security Mode** (default): Face recognition + auto-lock + intruder detection
- **Study Mode**: Head gestures control document scrolling
- **Presentation Mode**: Head gestures control slide navigation

## Default Credentials

- **Admin Password**: `password123` (change in code before production use)
- **Initial State**: System locked

## Configuration

### Auto-Lock Settings
Edit `backend/core/camera_worker.py`:
```python
self.auto_lock_timeout = 15      # Seconds before auto-lock
self.unlock_cooldown = 2         # Prevent rapid unlock/lock
self.intruder_cooldown = 5       # Alert throttling
```

### Face Recognition Threshold
Edit `backend/core/face_engine.py`:
```python
best_distance = 0.6  # Adjust sensitivity (lower = stricter)
```

### Gesture Control Sensitivity
Edit `backend/core/gesture_controller.py`:
- Adjust frame division regions (1/3, 2/3)
- Modify scroll/press timing with `gesture_cooldown`

## Troubleshooting

### Camera Not Opening
- Ensure camera is connected and not used by another application
- Check device manager for camera driver issues
- Try different USB port if using external camera

### Face Not Detected
- Ensure good lighting conditions
- Face should be 20-30cm from camera
- Remove sunglasses/heavy makeup
- Check camera focus

### Recognition Fails
- Register face multiple times from different angles
- Ensure face encoding was saved: check `models/known_faces/`
- Lower `best_distance` threshold in face_engine.py for stricter matching

### Auto-Lock Not Working
- Verify "Enable Auto Lock" button is activated
- Check `auto_lock_timeout` setting (minimum 10 seconds recommended)
- Ensure face is leaving camera frame completely

### Program Crashes
- Check logs in `logs/security_logs.db`
- Verify all required Python packages installed: `pip list`
- Ensure model file exists at `models/shape_predictor_68_face_landmarks.dat`

## File Structure

```
AI-ISIS/
├── backend/
│   ├── core/              # Core functionality
│   │   ├── face_engine.py          # Face detection and recognition
│   │   ├── camera_worker.py        # Camera processing thread
│   │   ├── gesture_controller.py   # Gesture recognition
│   │   └── security_monitor.py     # Lock/unlock control
│   ├── utils/             # Utilities
│   │   ├── database.py             # SQLite logging
│   │   ├── model_downloader.py     # Model downloading
│   │   ├── path_manager.py         # Directory management
│   │   └── logger.py               # Logging utilities
│   └── backend_app.py     # Backend initialization
├── frontend/
│   ├── ui/                # User interface
│   │   ├── main_window.py          # Main application window
│   │   ├── dashboard_tab.py        # Dashboard controls
│   │   ├── users_tab.py            # User management
│   │   ├── logs_tab.py             # Log viewer
│   │   ├── modes_tab.py            # Mode information
│   │   └── toast.py                # Notification system
│   └── assets/            # UI resources
├── logs/                  # Application logs
│   ├── security_logs.db            # SQLite database
│   └── intruders/                  # Intruder images
├── models/                # ML models
│   ├── known_faces/                # Face encodings (.npy files)
│   ├── face_images/                # User photos
│   └── shape_predictor_68_face_landmarks.dat
├── requirements.txt       # Python dependencies
└── run_frontend.py        # Application entry point
```

## Security Considerations

1. **Change Default Password**: Modify admin password in main_window.py
2. **Secure Face Data**: Protect `models/known_faces/` directory
3. **Regular Backups**: Backup `logs/security_logs.db`
4. **Update Dependencies**: Keep packages up-to-date: `pip install --upgrade`
5. **Network Access**: Don't expose application without proper authentication

## Performance Tips

- Close unnecessary background applications
- Ensure adequate GPU memory if available
- Use good lighting conditions for better recognition
- Adjust camera resolution if experiencing lag

## Future Enhancements

- [ ] Anti-spoofing (liveness detection)
- [ ] Mobile app integration
- [ ] Multi-camera support
- [ ] Advanced encryption for face data
- [ ] Email/SMS alerts
- [ ] Web dashboard
- [ ] Machine learning model improvements

## Support & Issues

If you encounter issues:
1. Check troubleshooting section above
2. Review logs in `logs/security_logs.db`
3. Verify all dependencies installed correctly
4. Test with sample images before real use

## License

This project uses:
- **dlib**: Boost Software License
- **face_recognition**: MIT License
- **OpenCV**: Apache 2 License
- **PyQt6**: GPL v3 License

## Version History

### v14.0 (Current)
- Fixed auto-lock timing issues
- Improved face recognition accuracy
- Enhanced error handling
- Thread-safe database operations
- Better gesture control
- Comprehensive logging

### Previous Versions
- Various UI/UX improvements
- Bug fixes and optimizations