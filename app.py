from flask import Flask, request, jsonify, send_from_directory
from PIL import Image
import numpy as np
import os
from werkzeug.utils import secure_filename
import uuid
from datetime import datetime
import io

app = Flask(__name__, static_folder='static', static_url_path='')

# Configuration - Use /tmp for Vercel serverless
UPLOAD_FOLDER = '/tmp/uploads' if os.path.exists('/tmp') else 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Check if file has an allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_image_fingerprint(image_path):
    """
    This function turns an image into a simple code (hash) using Pillow.
    """
    try:
        # 1. Read the image
        img = Image.open(image_path)
        
        # 2. Shrink it to 8x8 pixels (simplifies the image)
        img_resized = img.resize((8, 8), Image.Resampling.LANCZOS)
        
        # 3. Turn it to Black & White (Grayscale)
        img_gray = img_resized.convert('L')
        
        # 4. Convert to numpy array
        pixels = np.array(img_gray, dtype=np.float32)
        
        # 5. Find the average brightness
        avg_brightness = pixels.mean()
        
        # 6. Create the fingerprint:
        # If a pixel is brighter than average, it's a 1. If darker, it's a 0.
        fingerprint = []
        for row in range(8):
            for col in range(8):
                pixel_value = pixels[row, col]
                if pixel_value > avg_brightness:
                    fingerprint.append(1)
                else:
                    fingerprint.append(0)
        
        return fingerprint
    except Exception as e:
        print(f"Error processing image {image_path}: {e}")
        return None


def calculate_difference(hash1, hash2):
    """
    Compares two fingerprints.
    Returns the number of differences (0 means they are identical).
    """
    if hash1 is None or hash2 is None:
        return 100  # High number means "totally different"

    differences = 0
    for i in range(64):  # Compare all 64 bits
        if hash1[i] != hash2[i]:
            differences += 1

    return differences


@app.route('/')
def index():
    """Serve the main page"""
    return send_from_directory('static', 'index.html')


@app.route('/upload', methods=['POST'])
def upload_files():
    """Handle multiple file uploads"""
    if 'files[]' not in request.files:
        return jsonify({'error': 'No files provided'}), 400
    
    files = request.files.getlist('files[]')
    
    if len(files) == 0:
        return jsonify({'error': 'No files selected'}), 400
    
    uploaded_files = []
    
    for file in files:
        if file and allowed_file(file.filename):
            # Generate unique filename
            original_filename = secure_filename(file.filename)
            extension = original_filename.rsplit('.', 1)[1].lower()
            unique_filename = f"{uuid.uuid4().hex}.{extension}"
            
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(filepath)
            
            uploaded_files.append({
                'filename': unique_filename,
                'original_name': original_filename
            })
    
    return jsonify({
        'success': True,
        'files': uploaded_files,
        'count': len(uploaded_files)
    })


@app.route('/find-duplicates', methods=['POST'])
def find_duplicates():
    """Process uploaded images and find duplicates"""
    data = request.get_json()
    
    if not data or 'files' not in data:
        return jsonify({'error': 'No files provided'}), 400
    
    files = data['files']
    
    # 1. Get fingerprints for all images
    database = {}
    
    for file_info in files:
        filename = file_info['filename']
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if os.path.exists(filepath):
            fingerprint = get_image_fingerprint(filepath)
            if fingerprint is not None:
                database[filename] = {
                    'fingerprint': fingerprint,
                    'original_name': file_info['original_name']
                }
    
    # 2. Compare every image against every other image
    filenames = list(database.keys())
    duplicates = []
    
    for i in range(len(filenames)):
        for j in range(i + 1, len(filenames)):
            file_A = filenames[i]
            file_B = filenames[j]
            
            fingerprint_A = database[file_A]['fingerprint']
            fingerprint_B = database[file_B]['fingerprint']
            
            # Calculate how different they are
            diff = calculate_difference(fingerprint_A, fingerprint_B)
            
            # If difference is 0 or very small (<= 5), it is a duplicate
            if diff <= 5:
                duplicates.append({
                    'image1': {
                        'filename': file_A,
                        'original_name': database[file_A]['original_name'],
                        'url': f'/uploads/{file_A}'
                    },
                    'image2': {
                        'filename': file_B,
                        'original_name': database[file_B]['original_name'],
                        'url': f'/uploads/{file_B}'
                    },
                    'difference': diff,
                    'similarity': round((64 - diff) / 64 * 100, 1)
                })
    
    return jsonify({
        'success': True,
        'total_images': len(database),
        'duplicates': duplicates,
        'duplicate_count': len(duplicates)
    })


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/clear', methods=['POST'])
def clear_uploads():
    """Clear all uploaded files"""
    try:
        for filename in os.listdir(app.config['UPLOAD_FOLDER']):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            if os.path.isfile(filepath):
                os.remove(filepath)
        return jsonify({'success': True, 'message': 'All files cleared'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# For Vercel serverless
# Export the Flask app
handler = app

if __name__ == '__main__':
    print("🚀 Starting Duplicate Image Finder...")
    print("📂 Upload folder:", os.path.abspath(UPLOAD_FOLDER))
    print("🌐 Open your browser to: http://localhost:5000")
    print("-" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)
