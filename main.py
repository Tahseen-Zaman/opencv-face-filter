import cv2
import dlib
import numpy as np

def create_bounding_box(img, points, scale=5, pad=5):
    x, y, w, h = cv2.boundingRect(points)
    x1 = max(x - pad, 0)
    y1 = max(y - pad, 0)
    x2 = min(x + w + pad, img.shape[1])
    y2 = min(y + h + pad, img.shape[0])
    img_crop = img[y1:y2, x1:x2]
    img_resize = cv2.resize(img_crop, (0, 0), None, scale, scale)
    return img_resize

def nothing(x):
    pass

def main():
    # Face detection
    detector = dlib.get_frontal_face_detector()
    predictor = dlib.shape_predictor('shape_predictor_81_face_landmarks.dat')

    # Read and resize image
    img = cv2.imread('face_001.webp')
    img = cv2.resize(img, (0, 0), None, 0.5, 0.5)
    img_original = img.copy()

    img_gray = cv2.cvtColor(img_original, cv2.COLOR_BGR2GRAY)
    faces = detector(img_gray)

    if len(faces) == 0:
        print("No faces detected!")
        return

    # For simplicity, take first face
    face = faces[0]
    landmarks = predictor(img_gray, face)
    my_points = []
    for n in range(0, 81):
        x = landmarks.part(n).x
        y = landmarks.part(n).y
        my_points.append([x, y])

    lips_points = np.array(my_points[48:68])  # Outer+inner lips
    image_lips = create_bounding_box(img_original, lips_points, scale=5, pad=5)

    # Create window with trackbars
    cv2.namedWindow("Colored Lips")
    cv2.createTrackbar("B", "Colored Lips", 153, 255, nothing)
    cv2.createTrackbar("G", "Colored Lips", 0, 255, nothing)
    cv2.createTrackbar("R", "Colored Lips", 153, 255, nothing)

    while True:
        # Get color from trackbars
        b = cv2.getTrackbarPos("B", "Colored Lips")
        g = cv2.getTrackbarPos("G", "Colored Lips")
        r = cv2.getTrackbarPos("R", "Colored Lips")

        # Create colored lips mask
        mask = np.zeros_like(img_original)
        cv2.fillPoly(mask, [lips_points], (b, g, r))
        mask_blurred = cv2.GaussianBlur(mask, (15, 15), 0)

        # Merge mask with original
        img_colored = cv2.addWeighted(img_original, 1, mask_blurred, 0.6, 0)

        # Show images
        cv2.imshow("Cropped Lips", image_lips)
        cv2.imshow("Original Image", img_original)
        cv2.imshow("Colored Lips", img_colored)

        # Exit on ESC
        key = cv2.waitKey(1) & 0xFF
        if key == 27:
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
