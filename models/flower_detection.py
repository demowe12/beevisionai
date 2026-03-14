import cv2
import numpy as np

class FlowerDetector:

    def detect_flowers(self, image):

        # convert to HSV
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

        # detect bright colorful regions (flowers)
        lower = np.array([0, 40, 40])
        upper = np.array([180, 255, 255])

        mask = cv2.inRange(hsv, lower, upper)

        # remove green vegetation
        lower_green = np.array([35, 40, 40])
        upper_green = np.array([85, 255, 255])

        green_mask = cv2.inRange(hsv, lower_green, upper_green)

        mask = cv2.subtract(mask, green_mask)

        # blur to smooth noise
        mask = cv2.GaussianBlur(mask, (5,5),0)

        # detect edges
        edges = cv2.Canny(mask, 50, 150)

        # find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        flower_count = 0

        for cnt in contours:

            area = cv2.contourArea(cnt)

            if area > 500:   # ignore tiny noise
                flower_count += 1
                cv2.drawContours(image, [cnt], -1, (0,255,0), 2)

        density_score = min(flower_count / 10, 1)

        return density_score