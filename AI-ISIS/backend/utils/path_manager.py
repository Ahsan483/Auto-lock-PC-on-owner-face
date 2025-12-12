import os

def ensure_directories():
    """Create all required directories for the application"""
    base_dirs = [
        'logs',
        'logs/intruders',
        'models',
        'models/known_faces',
        'models/face_images'
    ]
    
    for dir_path in base_dirs:
        try:
            os.makedirs(dir_path, exist_ok=True)
        except Exception as e:
            print(f"Warning: Could not create directory {dir_path}: {e}")
            # Continue anyway, will create on-demand when needed
