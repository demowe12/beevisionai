import cv2
import numpy as np

def read_image(upload):

    file_bytes = np.asarray(bytearray(upload.read()), dtype=np.uint8)

    img = cv2.imdecode(file_bytes, 1)

    return img