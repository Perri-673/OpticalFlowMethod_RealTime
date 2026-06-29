import cv2

def initialize_camera(index=0):
    camera = cv2.VideoCapture(index)

    if not camera.isOpened():
        raise RuntimeError("Could not open webcam.")

    return camera