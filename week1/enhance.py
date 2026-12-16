# image enhancement
import cv2
import numpy as np
image = cv2.imread('car.jfif')
if image is None:
    print('No image found')
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow('Original', image)
    cv2.imshow('Gray', gray)
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    sharpened = cv2.filter2D(image, -1, kernel)
    cv2.imshow('Sharpened', sharpened)
    equalized = cv2.equalizeHist(gray)
    cv2.imshow('Equalized', equalized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
