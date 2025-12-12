import os
import urllib.request
import bz2

MODEL_URL = 'https://github.com/davisking/dlib-models/raw/master/shape_predictor_68_face_landmarks.dat.bz2'
MODEL_PATH = 'models/shape_predictor_68_face_landmarks.dat'

def download_model():
    if os.path.exists(MODEL_PATH):
        return MODEL_PATH
    
    os.makedirs('models', exist_ok=True)
    bz2_path = MODEL_PATH + '.bz2'
    
    try:
        print('Downloading shape predictor (this can take 1-2 minutes)...')
        urllib.request.urlretrieve(MODEL_URL, bz2_path)
        print('Extracting model...')
        with bz2.open(bz2_path, 'rb') as src, open(MODEL_PATH, 'wb') as dst:
            dst.write(src.read())
        os.remove(bz2_path)
        print(f'Model downloaded successfully to {MODEL_PATH}')
        return MODEL_PATH
    except Exception as e:
        print(f'Model download failed: {e}')
        if os.path.exists(bz2_path):
            os.remove(bz2_path)
        raise
