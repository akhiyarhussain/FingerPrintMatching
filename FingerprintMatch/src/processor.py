import cv2

def prepare_image(path):
    img = cv2.imread(path, 0) # Load as grayscale
    if img is None:
        return None
    
    # Clean noise and enhance ridges
    img = cv2.equalizeHist(img)
    enhanced = cv2.adaptiveThreshold(
        img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY, 11, 2
    )
    return enhanced