import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("Dog2.jpg")

image_rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.show()

cropped_image=img[420:640, 815:1100]
cropped_rgb=cv2.cvtColor(cropped_image,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("Cropped Region")
plt.show()

(h,w)=img.shape[:2]
center = (w//2,h//2)
M = cv2.getRotationMatrix2D(center,45,1.0)
rotated=cv2.warpAffine(img,M,(w,h))
rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated image")
plt.show()

brightness_matrix=np.ones(img.shape,dtype="uint8")*30
brighter=cv2.add(img,brightness_matrix)
brighter_rgb=cv2.cvtColor(brighter,cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.title("Brighter Image")
plt.show()