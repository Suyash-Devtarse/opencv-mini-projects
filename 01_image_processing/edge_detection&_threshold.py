def detection():
    import cv2
    
    def show(img):
        cv2.imshow("resulted image ",img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        return
    
    src=str(input("enter the image path "))
    choice=int(input("(1) for detecting edges on a image \n(2) for seperating item from background  \nenter your option "))
    image=cv2.imread(src,cv2.IMREAD_GRAYSCALE)
    
    if choice==1:
        edge=cv2.Canny(image,30,100)
        cv2.imshow("orignal image",image)
        show(edge)

    elif choice==2:
        ret, sep=cv2.threshold(image,50,220,cv2.THRESH_BINARY)
        cv2.imshow("orignal image",image)
        show(sep)
    else:
        exit()

detection()