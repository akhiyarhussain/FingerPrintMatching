import cv2
from src.processor import prepare_image
from src.matcher import get_match_data

def check_identity():
    # Define your two images here
    path_1 = "images/registered.png"
    path_2 = "images/input.png"

    # 1. Prepare
    img1 = prepare_image(path_1)
    img2 = prepare_image(path_2)

    if img1 is None or img2 is None:
        print("Error: One or both images could not be found.")
        return

    # 2. Match
    score, kp1, kp2, matches = get_match_data(img1, img2)

    # 3. Final Result
    # 20+ matches is usually the standard for "Same Person"
    print(f"Match Score: {score}")
    
    if score >= 20:
        print("VERDICT: MATCHED 🔓")
    else:
        print("VERDICT: NOT MATCHED 🚫")

    # 4. Show the visual comparison
    result_view = cv2.drawMatches(img1, kp1, img2, kp2, matches[:30], None, flags=2)
    cv2.imshow("Fingerprint Comparison", result_view)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    check_identity()