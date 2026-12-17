import cv2 
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision


class HandDetector: 
    def __init__(self, model_path, max_hands=2): 
        base_options = python.BaseOptions(
            model_asset_path = model_path
        )

        options = vision.HandLandmarkerOptions(
            base_options = base_options, 
            running_mode = vision.RunningMode.VIDEO, 
            num_hands = max_hands
        )

        self.detector = (
            vision.HandLandmarker.create_from_options(options)
        )

        self.mp = mp 

        self.last_timestamp = -1

    def detect(self, frame, timestamp): 

        rgb = cv2.cvtColor(
            frame, 
            cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format = mp.ImageFormat.SRGB, 
            data=rgb
        )

        timestamp = max(
            timestamp, 
            self.last_timestamp + 1
        )

        self.last_timestamp = timestamp

        return self.detector.detect_for_video(
            mp_image, 
            timestamp
        )

    def close(self): 
        self.detector.close()
