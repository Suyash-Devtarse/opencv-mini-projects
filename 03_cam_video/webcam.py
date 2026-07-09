import cv2

cam=cv2.VideoCapture(0)

while True:
    ret,frame=cam.read()
    
    if not ret:
        print("cam error")
        break
    cv2.imshow("showing video",frame)
    if cv2.waitKey(1)& 0xFF==('q'):
        break

cam.release()
cv2.destroyAllWindows()