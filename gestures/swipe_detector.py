import time
from collections import deque

class SwipeDetector:

    def __init__(self, threshold=0.25, time_window=0.45):
        self.positions = deque()
        self.threshold = threshold
        self.time_window = time_window
        self.cooldown = 0.7
        self.last_swipe_time = 0

    def detect_swipe(self, landmarks): 

        now = time.monotonic()

        wrist_x = landmarks[0].x

        self.positions.append((now, wrist_x))

        while self.positions and now - self.positions[0][0] > self.time_window: 
            self.positions.popleft()

        if len(self.positions) < 2: 
            return None

        start_x = self.positions[0][1]
        movement = wrist_x - start_x

        if now - self.last_swipe_time < self.cooldown:
            return None

        if movement > self.threshold: 
            self.last_swipe_time = now
            self.positions.clear()
            return "SWIPE_RIGHT"

        if movement < -self.threshold: 
            self.last_swipe_time = now
            self.positions.clear()
            return "SWIPE_LEFT"

        return None
