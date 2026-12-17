import cv2
import time

from camera.camera_manager import CameraManager
from detectors.hand_detector import HandDetector
from detectors.face_detector import FaceDetector
from gestures.hand_gesture_detector import HandGestureDetector
from gestures.spotify_controller import SpotifyController
from gestures.swipe_detector import SwipeDetector

HAND_MODEL = "models/hand_landmarker.task"
FACE_MODEL = "models/face_landmarker.task"

def draw_hand_landmarks(frame, result): 

    height, width, _ = frame.shape

    connections = (
        cv2, [
            (0, 1), (1, 2), (2, 3), (3, 4),
            (0, 5), (5, 6), (6, 7), (7, 8),
            (5, 9), (9, 10), (10, 11), (11, 12),
            (9, 13), (13, 14), (14, 15), (15, 16),
            (13, 17), (17, 18), (18, 19), (19, 20),
            (0, 17)
        ]
    )[1]

    for hand in result.hand_landmarks: 

        points = []

        for landmark in hand: 
            x = int(landmark.x * width)
            y = int(landmark.y * height)

            points.append((x, y))

            cv2.circle(
                frame, 
                (x, y), 
                4, 
                (0, 255, 255), 
                -1
            )

        for start, end in connections: 
            cv2.line(
                frame, 
                points[start], 
                points[end],
                (255, 180, 0), 
                2
            )

def draw_face_landmarks(frame, result): 

    height, width, _= frame.shape

    for face in result.face_landmarks: 

        for landmark in face: 

            x = int(landmark.x * width)
            y = int(landmark.y * height)

            cv2.circle(
                frame, 
                (x, y), 
                1, 
                (0, 255, 0), 
                -1
            )

def main(): 

    spotify = SpotifyController()
    gesture_detector = HandGestureDetector()
    swipe_detector = SwipeDetector()

    spotify_opened = False
    previous_gesture = None
    gesture_frames = 0

    camera = CameraManager()

    hands = HandDetector(
        HAND_MODEL, 
        max_hands=2
    )

    face = FaceDetector(FACE_MODEL)

    start_time = time.monotonic()
    previous_fps_time = start_time
    frame_count = 0
    fps = 0

    camera.start()

    print("Gesture Radio vision engine started")
    print("Press q to exit")

    try: 

        while True: 

            frame = camera.read_frame()

            if frame is None: 
                break 

            timestamp = int(
                (time.monotonic() - start_time) * 1000
            )

            hand_result = hands.detect(
                frame, 
                timestamp
            )

            if hand_result.hand_landmarks: 

                landmarks = hand_result.hand_landmarks[0]

                gesture = gesture_detector.detect_gesture(landmarks)

                swipe = swipe_detector.detect_swipe(landmarks)

                if swipe == "SWIPE_RIGHT":
                    spotify.next_track()

                if swipe == "SWIPE_LEFT": 
                    spotify.prev_track()

                if gesture == previous_gesture: 
                    gesture_frames += 1

                else: 
                    previous_gesture = gesture
                    gesture_frames = 1

                cv2.putText(
                    frame, 
                    f"GESTURE: {gesture}", 
                    (20, 150), 
                    cv2.FONT_HERSHEY_SIMPLEX, 
                    0.7, 
                    (0, 255, 0),
                    2
                )

                if gesture_frames == 5: 

                    print("Stable gesture detected:", gesture)
                    if gesture == "OPEN_PALM" and not spotify_opened:
                        spotify.open_spotify()
                        spotify_opened = True

                    elif gesture == "FIST": 
                        spotify.pause()

                    elif gesture == "THUMBS_UP":
                        spotify.play()

                    elif gesture == "UNKNOWN":
                        spotify_opened = False
            else:
                previous_gesture = None
                gesture_frames= 0
                spotify_opened = False


            face_result = face.detect(
                frame, 
                timestamp
            )

            draw_hand_landmarks(
                frame, 
                hand_result
            )

            draw_face_landmarks(
                frame, 
                face_result
            )

            frame_count += 1

            now = time.monotonic()

            if now - previous_fps_time >= 1: 

                fps = frame_count / (
                    now - previous_fps_time
                )

                frame_count = 0
                previous_fps_time = now

            hand_count = len(
                hand_result.hand_landmarks
            )

            face_count = len(
                face_result.face_landmarks
            )

            cv2.putText(
                frame, 
                f"HANDS: {hand_count}", 
                (20, 35), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, 
                (0, 255, 255),
                2
            )

            cv2.putText(
                frame, 
                f"FACES: {face_count}", 
                (20, 70), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, 
                (0, 255, 255),
                2
            )

            cv2.putText(
                frame, 
                f"FPS: {fps:.1f}", 
                (20, 108), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, 
                (0, 255, 255),
                2
            )  

            cv2.imshow(
                "GESTURE RADIO - VISION ENGINE", 
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break          

    finally: 

        camera.release()
        hands.close()
        face.close()

        cv2.destroyAllWindows()

if __name__ == "__main__": 
    main()
