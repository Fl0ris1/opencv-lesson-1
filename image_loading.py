import cv2
import os


img=cv2.imread("pikacchu.png",0)
cv2.imshow("Grayscale pikachu",img)
cv2.waitKey(0)

cv2.destroyAllWindows()
