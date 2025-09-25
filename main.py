import cv2

image = cv2.imread('image.png')
cv2.imshow('window', image)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow('gray', gray)
size = cv2.resize(image,(1000,100))
cv2.imshow('size', size)
border = cv2.Canny(gray,100,200)
cv2.imshow('border', border)
rotate = cv2.rotate(image,cv2.ROTATE_180)
cv2.imshow('rotate', rotate)
blur = cv2.GaussianBlur(image,(15,15), 0)
cv2.imshow('blur', blur)

cv2.waitKey(0)
cv2.destroyAllWindows()