def convert_gray(location):
    import cv2
    image = cv2.imread(location)
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    cv2.imshow("image displayed",image)
    cv2.imshow("gray image displayed",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return("succesfully completed")

convert_gray("cv_mini_projects\\01_image_processing\\test.png")
