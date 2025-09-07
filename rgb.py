import cv2

image=cv2.imread("pikacchu.png")

B,G,R=cv2.split(image)

cv2.imshow("Blue Saturation",B)
cv2.waitKey(0)
cv2.imshow("Green Saturation",G)
cv2.waitKey(0)
cv2.imshow("Red Saturation",R)
cv2.waitKey(0)

cv2.destroyAllWindows()