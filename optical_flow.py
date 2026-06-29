import cv2
import numpy as np


class OpticalFlowTracker:

    def __init__(self):

        self.previous_gray = None

    def process(self, frame):

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if self.previous_gray is None:
            self.previous_gray = gray
            return frame

        # Dense Optical Flow (Farnebäck)
        flow = cv2.calcOpticalFlowFarneback(
            self.previous_gray,
            gray,
            None,
            pyr_scale=0.5,
            levels=3,
            winsize=15,
            iterations=3,
            poly_n=5,
            poly_sigma=1.2,
            flags=0
        )

        output = frame.copy()

        step = 30  # Distance between arrows

        h, w = gray.shape

        for y in range(0, h, step):
            for x in range(0, w, step):

                dx, dy = flow[y, x]

                end_x = int(x + dx * 5)
                end_y = int(y + dy * 5)

                cv2.arrowedLine(
                    output,
                    (x, y),
                    (end_x, end_y),
                    (0, 255, 0),
                    1,
                    tipLength=0.3
                )

        self.previous_gray = gray

        return output