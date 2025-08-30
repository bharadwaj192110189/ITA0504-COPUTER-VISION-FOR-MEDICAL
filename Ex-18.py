import cv2
import numpy as np
original_image = cv2.imread('tree.jpg')
roi = original_image[100:300, 200:400]
cv2.imshow('Cropped ROI', roi)
cv2.waitKey(0)
output_image = original_image.copy()
output_image[50:250, 50:250] = roi
cv2.imshow('Image with Pasted ROI', output_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
