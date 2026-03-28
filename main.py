import cv2 
import numpy as np
#function to apply the cokor filter 
def apply_color_filter(image,filter_type):
    #copy the image
    filtered_image=image.copy()
    if filter_type=="red_tint":
        #remove blue and green
       filtered_image[:,:,1]=0
       filtered_image[:,:,0]=0
    elif filter_type=="blue_tint":
        #remove red and green
        filtered_image[:,:,1]=0
        filtered_image[:,:,2]=0
    elif filter_type=="green_tint":
        #remove red and blue
        filtered_image[:,:,0]=0
        filtered_image[:,:,2]=0 
    #return the modified image
    return filtered_image
#image path
image=cv2.imread("image.png")  
#image did not read
if image is None:
    print("Error.image not found")
else:
    #default filter
    filter_type="original"
    #instructions
    print("Press the following keys to apply filters:")
    print("v-Red Tint")
    print("p-Green Tint")
    print("b-Blue Tint")
    print("q-Exit")        
    while True:
        #apply the filter on the image
        filtered_image=apply_color_filter(image,filter_type)
        #show the original image
        cv2.imshow("original Image",filtered_image)
        #wait for the user to press a button
        key=cv2.waitKey(0) &0xFF
        if key==ord('v'):
            filter_type="red_tint"
        elif key==ord('p'):
            filter_type="green_tint"
        elif key==ord('b'):
            filter_type="blue_tint"
        elif key==ord('o'):
            cv2.imshow("Original image",image)    
        elif key==ord('q'):
            print("Exiting")
            break
        else:
            print("Invalid option")
#close all the windows
cv2.destroyAllWindows()           
                            
        