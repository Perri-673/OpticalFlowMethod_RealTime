import cv2

from camera import initialize_camera
from optical_flow import OpticalFlowTracker


camera = initialize_camera()

tracker = OpticalFlowTracker()

while True:

    ret, frame = camera.read()

    if not ret:
        break

    output = tracker.process(frame)

    cv2.imshow("Lucas-Kanade Optical Flow", output)

    if cv2.waitKey(30) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()