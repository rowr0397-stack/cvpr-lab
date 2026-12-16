# load and display an image
import cv2
image = cv2.imread('car.jfif')
if image is None:
    print('Image not found')
else:
    print('Image dimensions:', image.shape)
    cv2.imshow('Cat', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
