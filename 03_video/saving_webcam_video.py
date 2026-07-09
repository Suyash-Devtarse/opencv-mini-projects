import cv2
cam=cv2.VideoCapture(0)
codec=cv2.VideoWriter_fourcc(*'XVID')
frame_width=int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height=int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))
recorder=cv2.VideoWriter("firstvideo.mp4",codec,30,(frame_width,frame_height))

while True:
    ret,frame=cam.read()
    
    if not ret:
        print("cam error")
        break
    recorder.write(frame)
    cv2.imshow("showing video",frame)
    if cv2.waitKey(1)& 0xFF== ord('q'):
        break

cam.release()
cv2.destroyAllWindows()