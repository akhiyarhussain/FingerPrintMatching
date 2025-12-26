import os
import cv2
from flask import Flask, render_template, request
from src.processor import prepare_image
from src.matcher import get_match_data

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    score = 0
    
    if request.method == 'POST':
        # Check if files were uploaded
        if 'file1' not in request.files or 'file2' not in request.files:
            return render_template('index.html', result="No files uploaded")

        file1 = request.files['file1']
        file2 = request.files['file2']
        
        # Create upload folder if it doesn't exist
        if not os.path.exists(app.config['UPLOAD_FOLDER']):
            os.makedirs(app.config['UPLOAD_FOLDER'])

        path1 = os.path.join(app.config['UPLOAD_FOLDER'], 'reg.png')
        path2 = os.path.join(app.config['UPLOAD_FOLDER'], 'input.png')
        
        file1.save(path1)
        file2.save(path2)

        # Process and Match
        img1 = prepare_image(path1)
        img2 = prepare_image(path2)
        
        if img1 is not None and img2 is not None:
            score, kp1, kp2, matches = get_match_data(img1, img2)
            
            # 20 matches is a standard threshold for success
            if score >= 20:
                result = "MATCHED 🔓"
            else:
                result = "NOT MATCHED 🚫"
        else:
            result = "Error processing images."

    return render_template('index.html', result=result, score=score)

if __name__ == '__main__':
    app.run(debug=True)