import cv2

def prepare_image(path):
    # Load in grayscale
    img = cv2.imread(path, 0)
    if img is None:
        return None
    
    # Increase contrast
    img = cv2.equalizeHist(img)
    # Binary thresholding for clear ridges
    enhanced = cv2.adaptiveThreshold(
        img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY, 11, 2
    )
    return enhanced