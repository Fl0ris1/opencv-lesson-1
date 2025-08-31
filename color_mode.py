import cv2
import os

img=cv2.imread("pikacchu.png",0)
cv2.imshow("Grayscale Pikachu",img)
cv2.waitKey(0)

#loading image back to color mode

img=cv2.imread("pikacchu.png",1)
cv2.imshow("Original Pikachu",img)
cv2.waitKey(0)

cv2.destroyAllWindows()
