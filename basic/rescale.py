import cv2 as cv

# img = cv.imread('Photos\cat.jpg')
# cv.imshow('Cat', img)

# def rescaleFrame(frame, scale = 0.75):
#     # Images, videos, Live video
#     widht = int(frame.shape[1] * scale )
#     height = int(frame.shape[0] * scale )
    
#     dimension = (widht,height)

#     return cv.resize(frame, dimension, interpolation=cv.INTER_AREA)
# resized_image = rescaleFrame(img)
# cv.imshow('Image',resized_image)

def Changeres(width,height):
    # Live Video
    capture.set(3,width)
    capture.set(4,height)
    
# reading videos

capture = cv.VideoCapture(0)
Changeres(600, 400)

while True:
    isTrue, frame = capture.read()
    # frame_resized = rescaleFrame(frame,scale=.2)  
    cv.imshow("Video",frame)
    if cv.waitKey(20) & 0xff==ord('d'):
        break

capture.release()
cv.destroyAllWindows()
cv.waitKey(0)
