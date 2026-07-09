def convert_gray(location):
    import cv2
    image = cv2.imread(location)
    cv2.imshow("image displayed",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    cv2.imshow("image displayed",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    new=str(input("enter new name for file with extenstion "))
    cv2.imwrite(new,gray)
    return("succesfully completed")

convert_gray("test.png")
