import cv2
import os

img=cv2.imread("pikacchu.png",0)
saved_directory="C:\outputs"
os.chdir(saved_directory)
cv2.imwrite("GrayscalePikachu.png",img)
print("Image saved succesfully")
cv2.destroyAllWindows()
