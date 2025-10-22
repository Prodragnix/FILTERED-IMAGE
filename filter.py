import cv2
import numpy as np
def apply(image,filter_type):
    image1=cv2.imread('/Users/Neil/Desktop/Codingal/Intro to open CV/WhatsApp Image 2025-07-20 at 13.25.18.jpeg')
    filter_image=image.copy()
    if filter_type=='red_tint':
        filter_image[:,:,1]=0 #Green channnel to 0
        filter_image[:,:,0]=0 #Blue channel to 0
    elif filter_type=='blue_tint':
        filter_image[:,:,1]=0 #Green channnel to 0
        filter_image[:,:,2]=0 #Red channel to 0
    elif filter_type=='green_tint':
        filter_image[:,:,0]=0 #Blue channnel to 0
        filter_image[:,:,2]=0 #Red channel to 0
    elif filter_type=='increased_red':
        filter_image[:,:,2]=cv2.add(filter_image[:,:,2],50)
    elif filter_type=='decreased_red':
        filter_image[:,:,2]=cv2.subtract(filter_image[:,:,2],50)
    elif filter_type=='decreased_blue':
        filter_image[:,:,0]=cv2.subtract(filter_image[:,:,0],50)
    elif filter_type=='increased_blue':
        filter_image[:,:,0]=cv2.add(filter_image[:,:,0],50)
    elif filter_type=='decreased_green':
        filter_image[:,:,1]=cv2.subtract(filter_image[:,:,1],50)
    elif filter_type=='increased_green':
        filter_image[:,:,1]=cv2.add(filter_image[:,:,1],50)
    elif filter_type=='original':
        cv2.imshow('Original image',image1)
    return filter_image
image_path='/Users/Neil/Desktop/Codingal/Intro to open CV/WhatsApp Image 2025-07-20 at 13.25.18.jpeg'
image=cv2.imread(image_path)
if image is None:
    print('ERROR!')
else:
    filter_type='original'
    print('Press the following keys to apply the filters:')
    print('r ---> Red Tint')
    print('g ---> Green Tint')
    print('b ---> Blue Tint')
    print('t ---> Increased Red')
    print('e ---> Drecreased Red')
    print('h ---> Increased Green')
    print('f ---> Drecreased Green')
    print('n ---> Increased Blue')
    print('v ---> Decreased Blue')
    print('o ---> Original image')
    print('q ---> Quit')
    while True:
        filter_image=apply(image,filter_type)
        cv2.imshow('Filtered Image',filter_image)
        key=cv2.waitKey(0) & 0xFF
        if key==ord('r'):
            filter_type='red_tint'
        elif key==ord('g'):
            filter_type='green_tint'
        elif key==ord('b'):
            filter_type='blue_tint'
        elif key==ord('t'):
            filter_type='increased_red'
        elif key==ord('e'):
            filter_type='decreased_red'
        elif key==ord('h'):
            filter_type='increased_green'
        elif key==ord('f'):
            filter_type='decreased_green'
        elif key==ord('n'):
            filter_type='increased_blue'
        elif key==ord('v'):
            filter_type='decreased_blue'
        elif key==ord('o'):
            filter_type='original'
        elif key==ord('q'):
            print('BYE! EXITING...')
            break
        else:
            print('INVALID KEY...')
cv2.destroyAllWindows()        
        
