import os

class UserService:
    def __init__(self, face_engine):
        self.face = face_engine

    def list_users(self):
        return list(self.face.known_faces.keys())

    def delete_user(self, name):
        np_path = f'models/known_faces/{name}.npy'
        img_path = f'models/face_images/{name}.jpg'
        try:
            if os.path.exists(np_path): os.remove(np_path)
            if os.path.exists(img_path): os.remove(img_path)
            del self.face.known_faces[name]
            return True
        except Exception:
            return False
