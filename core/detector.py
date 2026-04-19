import cv2
from config.settings import MOTION_AREA_THRESHOLD

class MotionDetector:

    def __init__(self):

        self.previous_frame = None

    def detect(self, frame):

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21,21), 0)

        if self.previous_frame is None:

            self.previous_frame = gray
            return False

        frame_diff = cv2.absdiff(self.previous_frame, gray)

        thresh = cv2.threshold(frame_diff,25,255,cv2.THRESH_BINARY)[1]

        thresh = cv2.dilate(thresh,None,iterations=2)

        contours,_ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        self.previous_frame = gray

        for contour in contours:

            if cv2.contourArea(contour) > MOTION_AREA_THRESHOLD:

                return True

        return False
