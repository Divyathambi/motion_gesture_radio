class HandGestureDetector: 

    def is_finger_extended(self, landmarks, tip, pip): 
        return landmarks[tip].y < landmarks[pip].y

    def is_thumbs_up(self, landmarks): 
        return (landmarks[4].y < landmarks[3].y 
                and landmarks[3].y < landmarks[2].y)


    def detect_gesture(self, landmarks): 

        index = self.is_finger_extended(landmarks, 8, 6)
        middle = self.is_finger_extended(landmarks, 12, 10)
        ring = self.is_finger_extended(landmarks, 16, 14)
        pinky = self.is_finger_extended(landmarks, 20, 18)

        extended_count = sum([index, middle, ring, pinky])

        if extended_count == 4:
            return "OPEN_PALM"

        if extended_count == 0 and self.is_thumbs_up(landmarks): 
            return "THUMBS_UP"

        if extended_count == 0: 
            return "FIST"

        return "UNKNOWN"