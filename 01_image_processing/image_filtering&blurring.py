def blur(src):
    import cv2
    import numpy as np
    
    def show(reimg):
        cv2.imshow("resulted image",reimg)
        cv2.waitKey(0)
        cv2.destroyAllWindows
        return

    choice=int(input("(1) for gaussain blur \n(2) for median blur \n(3) for smoothning of image \n enter yor choice= "))
    
    if choice==1:
        image=cv2.imread(src)
        gblur=cv2.GaussianBlur(image,(21,21),5)
        cv2.imshow("1st image",image)
        show(gblur)
    
    
    elif choice==2:
        image2=cv2.imread(src)
        mblur=cv2.medianBlur(image2,5)
        cv2.imshow("1st image",image2)
        show(mblur)
    
    elif choice==3:

        image3=cv2.imread(src)
        kernal_mat=np.array([
            [0,-1,0],
            [-1,5,-1],
            [0,-1,0]
        ])
        imsmooth=cv2.filter2D(image3,-1,kernal_mat)
        cv2.imshow("1st image",image3)
        show(imsmooth)
    else:
        print("choose correct option")
        exit()


blur("cv_mini_projects\\01_image_processing\\test5.jpg")