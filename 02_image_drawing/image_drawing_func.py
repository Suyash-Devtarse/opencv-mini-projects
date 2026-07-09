def editing(loca):
    import cv2
    
    def show(img):
        cv2.imshow("image displayed",img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        return
    
    image=cv2.imread(loca)
    thickness=5
    
    if image is not None:
        print("image loaded sucessfully")
        choic=int(input("enter your choise \nfor adding line (1)\nfor adding circle (2)\nfor adding rectangle(3)\nfor adding text(4) "))
        
        if choic==1:
            pt1x,pt1y=map(int,input("enter starting x & y coordinate for line ").split())
            pt2x,pt2y=map(int,input("enter ending x & y coordinate for line ").split())
            pt1=(pt1x,pt1y)
            pt2=(pt2x,pt2y)
            colob=(255,0,0)
            cv2.line(image,pt1,pt2,colob,thickness)
            show(image)

        elif choic==2:
            ctx,cty=map(int,input("enter certer for the circle as x&y ").split())
            center=(ctx,cty)
            radi=int(input("enter the radius for the circle "))
            color=(0,0,255)
            cv2.circle(image,center,radi,color,thickness)
            show(image)
            
        elif choic==3:
            p1x,p1y=map(int,input("enter top right x & y coordinate for line ").split())
            p2x,p2y=map(int,input("enter botom left x & y coordinate for line ").split())
            p1=(p1x,p1y)
            p2=(p2x,p2y)
            colog=(0,255,0)
            cv2.rectangle(image,p1,p2,colog,thickness)
            show(image)  
             
        elif choic==4:
            txt=input("enter the text you want to display ")
            btx,bty=map(int,input("enter the bottom point as x&y  ").split())
            bt=(btx,bty)
            font=cv2.FONT_HERSHEY_SIMPLEX
            colobl=(0,0,0)
            cv2.putText(image,txt,bt,font,1.2,colobl,thickness)
            show(image)
            
        else:
            print("choice invalid")
            exit()
    else:
        print("image is not loaded")
        exit()

#calling function
location=str(input("enter relative location of flie "))
editing(location)
        