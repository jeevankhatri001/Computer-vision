import cv2 as cv
import numpy as np


blank = np.zeros((500,500,3),dtype='uint8')
cv.imshow("Blank",blank)

#1. Give a colour to the blank image
# blank[200:300,300:400] = 0,255,0
# cv.imshow("Green",blank)

# 2 Draw a rectangle
# cv.rectangle(blank,(0,0),(250,250),(0,0,255),thickness=2)
# cv.rectangle(blank,(0,0),(250,250),(0,0,255),thickness=cv.FILLED)
#  cv.rectangle(blank,(0,0),(250,250),(0,0,255),thickness=-1)
# cv.imshow("Rectangle",blank)


#Draw a circle
# cv.circle(blank, (blank.shape[1]//2, blank.shape[0]//2) ,40 ,(255,0,0),thickness=-1)
# cv.imshow("Circle",blank)


#Draw a line
cv.line(blank,(0,0),(250,250),(255,255,0),thickness=5)
cv.imshow("Line",blank)

# Write text om image
cv.putText(blank,"hello",(255,255),cv.FONT_HERSHEY_COMPLEX,1.0,(0,255,0),thickness=2)
cv.imshow("Text",blank)

cv.waitKey(0)
