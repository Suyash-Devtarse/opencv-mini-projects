import cv2
image=cv2.imread("cv_mini_projects\\02_image_drawing\\test10.png")
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
_, thresh=cv2.threshold(gray,50,255,cv2.THRESH_BINARY)

contours, hierarcy=cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
drw=cv2.drawContours(image,contours,-1,(0,0,255),2)
cv2.imshow("orifinal image",thresh)
cv2.imshow("resulted image",drw)
cv2.waitKey(0)
cv2.destroyAllWindows()
