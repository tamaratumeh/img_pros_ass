
import cv2
import numpy as np
import os


#basic op
#1-Converting to different color spaces




img9= cv2.imread('C:/image_processing_dataset-final/img_9.png', cv2.IMREAD_COLOR)
cv2.imshow('original image', img9)
img_after  = cv2.cvtColor(img9, cv2.COLOR_BGR2HSV)
cv2.imshow("HSV image" ,img_after)
cv2.waitKey(0)
cv2.destroyAllWindows()


#2-Edit whole channel values

img8= cv2.imread('C:/image_processing_dataset-final/img_8.png', cv2.IMREAD_COLOR)
B, G, R= cv2.split(img8)
cv2.imshow("original", img8)
R_new=R+100
img_after2= cv2.merge((B, G, R_new))
cv2.imshow("merged", img_after2)
cv2.waitKey(0)
cv2.destroyAllWindows()

#3-Edit sequence of pixels values

img7 = cv2.imread('C:/image_processing_dataset-final/img_7.png', cv2.IMREAD_COLOR)
cv2.imshow("image before edit" ,img7)
img7[100:150,130:180] = (0, 255, 255)
cv2.imshow("image after editing",img7)
cv2.waitKey(0)
cv2.destroyAllWindows()

#4-crop
img6= cv2.imread('C:/image_processing_dataset-final/img_6.png', cv2.IMREAD_COLOR)
cv2.imshow("original" ,img6)
s=img6[0:120,0:150]
cv2.imshow("cropped" ,s)
cv2.waitKey(0)
cv2.destroyAllWindows()

#5-Visualizing the different color channels of an RGB image

img5= cv2.imread('C:/image_processing_dataset-final/img_5.png', cv2.IMREAD_COLOR)
B, G, R= cv2.split(img5)
cv2.imshow("original", img5)
cv2.imshow("blue", B)
cv2.imshow("Green", G)
cv2.imshow("red", R)
img_after3 = cv2.merge((B, G, R))
cv2.imshow("merged", img_after3)
cv2.waitKey(0)
cv2.destroyAllWindows()



#Geometric Operations

#1-scalling---------------------------

img10 = cv2.imread("C:/image_processing_dataset-final/img_10.png")

if img10 is None:
    print(" Image not found")
    exit()

scaled_up = cv2.resize(img10, None, fx=2, fy=1.5)

scaled_down = cv2.resize(img10, None, fx=0.5, fy=0.3)

cv2.imshow("Original", img10)
cv2.imshow("Scaled up", scaled_up)
cv2.imshow("Scaled down ", scaled_down)

cv2.waitKey(0)
cv2.destroyAllWindows()


#2-Rotation_________________-------------
img11 = cv2.imread('C:/image_processing_dataset-final/img_11.png')

height, width = img11.shape[:2]
center = (width // 2, height // 2)
angle = 45
scale = 1.0

rotation_matrix = cv2.getRotationMatrix2D(center, angle, scale)
img11_rotated = cv2.warpAffine(img11, rotation_matrix, (width, height))
cv2.imshow("original", img11)
cv2.imshow("after rotation by 45 degree",img11_rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()


#3-TRANSLATION-----------------------------------

img12 = cv2.imread('C:/image_processing_dataset-final/img_12.png')

if img12 is None:
    print(" Error:Image not found")
    exit()

(h, w) = img12.shape[:2]

tx = 120
ty = 30

M = np.float32([
    [1, 0, tx],
    [0, 1, ty]
])

shifted = cv2.warpAffine(img12, M, (w, h))

cv2.imshow("Original", img12)
cv2.imshow("Shifted Right and Down", shifted)

cv2.waitKey(0)
cv2.destroyAllWindows()




#4-Flipping_____________________________________________
img13 = cv2.imread('C:/image_processing_dataset-final/img_13.png')

rows, cols= img13.shape[:2]

M = np.float32([
    [1,  0,     0],
    [0, -1,  rows],
    [0,  0,     1]
])

reflected_img = cv2.warpPerspective(img13, M, (cols, rows))

cv2.imshow('original image', img13)
cv2.imshow('reflected image', reflected_img)

cv2.waitKey(0)
cv2.destroyAllWindows()


#5-Shearing__________________



img = cv2.imread("C:/image_processing_dataset-final/img_24.png")

(rows, col) = img.shape[:2]

M = np.float32([
    [1, 0.5, 0],
    [0, 1, 0],
    [0, 0, 1]
])

img2 = cv2.warpPerspective(img, M,(col, rows))

cv2.imshow("Original Image", img)
cv2.imshow("Warp Perspective Result", img2)

cv2.waitKey(0)
cv2.destroyAllWindows()


#Arithmetic Operations
#1-addition___________________

img14 = cv2.imread('C:/image_processing_dataset-final/img_14.png')
img15= cv2.imread('C:/image_processing_dataset-final/img_15.png')

result = cv2.add(img14, img15)

cv2.imshow('Image 1', img14)
cv2.imshow('Image 2', img15)
cv2.imshow('result Image', result)

cv2.waitKey(0)
cv2.destroyAllWindows()

#2-blind1_______________________
img16 = cv2.imread('C:/image_processing_dataset-final/img_16.png')
img17 = cv2.imread('C:/image_processing_dataset-final/img_17.png')
result = cv2.addWeighted(img16,.4,img17,.6,0)
cv2.imshow('Image 1', img16)
cv2.imshow('Image 2', img17)
cv2.imshow('result Image', result)
cv2.waitKey(0)
cv2.destroyAllWindows()



#blind2-------------------------
img16 = cv2.imread('C:/image_processing_dataset-final/img_16.png')
img17 = cv2.imread('C:/image_processing_dataset-final/img_17.png')
result = cv2.addWeighted(img16,.6,img17,.4,0)
cv2.imshow('Image 1', img16)
cv2.imshow('Image 2', img17)
cv2.imshow('result Image', result)
cv2.waitKey(0)
cv2.destroyAllWindows()




#3-substraction_--------------------------------
img18 = cv2.imread('C:/image_processing_dataset-final/img_18.png')
img19 = cv2.imread('C:/image_processing_dataset-final/img_19.png')
result = cv2.subtract(img18,img19)
cv2.imshow('Image 1', img18)
cv2.imshow('Image 2', img19)
cv2.imshow('result Image', result)
cv2.waitKey(0)
cv2.destroyAllWindows()

#4-division--------------------------

img20 = cv2.imread('C:/image_processing_dataset-final/img_20.png')
div_img=cv2.divide(img20,.9)
cv2.imshow('Image 1', img20)
cv2.imshow('Divided Image', div_img)
cv2.waitKey(0)
cv2.destroyAllWindows()



#5-Multiplication


img22 = cv2.imread('C:/image_processing_dataset-final/img_22.png')
img23 = cv2.imread('C:/image_processing_dataset-final/img_23.png')
multiplied_image = cv2.multiply(img22, img23)
cv2.imshow("img1", img22)
cv2.imshow("img2", img23)
cv2.imshow("Multiplied Image", multiplied_image)

cv2.waitKey(0)
cv2.destroyAllWindows()




#Q.2_resizing all img_________________________

input_folder = "C:/image_processing_dataset-final"

width, height = 130, 125

output_folder = "imgs_resized"
os.makedirs(output_folder, True)

for filename in os.listdir(input_folder):
        if filename.endswith(".png"):
            img_path = os.path.join(input_folder, filename)
            img = cv2.imread(img_path)
            if img is not None:
                resized_img = cv2.resize(img, (width, height))
                cv2.imwrite(os.path.join(output_folder, filename), resized_img)






 # Q.3_Image Classification__________________

                folder_path = "C:/image_processing_dataset-final"

                output_folder = os.path.join(folder_path, "enhanced_images")
                if not os.path.exists(output_folder):
                    os.makedirs(output_folder)

                for filename in os.listdir(folder_path):

                    if not filename.lower().endswith((".jpg", ".png", ".jpeg")):
                        continue

                    filepath = os.path.join(folder_path, filename)
                    img = cv2.imread(filepath)

                    if img is None:
                        print("Error loading:", filename)
                        continue

                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


                    hist = cv2.calcHist([gray], [0], None, [256], [0,256])
                    brightness = np.sum(hist * np.arange(256)) / gray.size

                    non_zero = np.where(hist > 0)[0]
                    spread = non_zero[-1] - non_zero[0]

                    laplacian = cv2.Laplacian(gray, cv2.CV_64F).var()

                    blurred = cv2.GaussianBlur(gray.astype(np.float64), (5, 5), 0)
                    noise_std = np.std(gray.astype(np.float64) - blurred)
                    sp_ratio = (np.sum(gray == 0) + np.sum(gray == 255)) / gray.size

                    if sp_ratio > 0.05 or noise_std > 15:
                        category = "Noisy Image"

                    elif laplacian < 100:
                        category = "Blurred Image"

                    elif brightness < 50:
                        category = "Low Light Image"

                    elif spread < 80:
                        category = "Low Contrast Image"

                    else:
                        category = "Normal Image"

                    print("Image:", filename)
                    print(" -> Category:", category)


                    if category == "Noisy Image":
                        enhanced = cv2.medianBlur(img, 5)
                        method = "Median Filter"


                    elif category == "Blurred Image":
                        kernel = np.array([[0, -1, 0],
                                           [-1, 5, -1],
                                           [0, -1, 0]], np.float32)
                        enhanced = cv2.filter2D(img, -1, kernel)
                        method = "Sharpening"


                    elif category == "Low Light Image":
                        gamma = 0.4

                        enhanced = np.array(255 * (img / 255) ** gamma,
                                            dtype='uint8')


                        method = "Gamma Correction"

                    elif category == "Low Contrast Image":
                        clahe = cv2.createCLAHE(2.0, (8, 8))
                        b, g, r = cv2.split(img)

                        b = clahe.apply(b)
                        g = clahe.apply(g)
                        r = clahe.apply(r)
                        enhanced = cv2.merge((b, g, r))
                        method = "CLAHE"

                    else:
                        enhanced = img
                        method = "No Enhancement"

                    print(" -> Enhancement:", method)

                    out_path = os.path.join(output_folder, "enhanced_" + filename)
                    cv2.imwrite(out_path, enhanced)

                    print("---------------------")
