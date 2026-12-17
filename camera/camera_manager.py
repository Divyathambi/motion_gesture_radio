import cv2

class CameraManager: 

    def __init__(self, camera_index=0): 
        self.camera_index = camera_index
        self.camera = None

    def start(self): 
        self.camera = cv2.VideoCapture(self.camera_index)

        if not self.camera.isOpened():
            raise RuntimeError("Unable to open webcam")

        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    def read_frame(self): 
        if self.camera is None: 
            return None

        success, frame = self.camera.read()

        if not success:
            return None

        return cv2.flip(frame, 1)

    def release(self):

        if self.camera is not None: 
            self.camera.release()
            self.camera = None
        