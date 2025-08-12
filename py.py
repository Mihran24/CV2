import cv2

image = cv2.imread('images.jpg')



cv2.namedWindow('Loaded IMage', cv2.WINDOW_AUTOSIZE)
cv2.resizeWindow('Loaded IMage', 500,500)


cv2.imshow('Loaded Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"Image DImensions: {image.shape}")