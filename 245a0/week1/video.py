# read and write video files
import cv2
video = cv2.VideoCapture('video.mp4')
while True:
    ret, frame = video.read()
    if not ret:
        break
    cv2.imshow('Video', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): # press q to quit
        break
video.release()
cv2.destroyAllWindows()