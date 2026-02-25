# 🔍 Duplicate Image Finder

A beautiful, modern web application that detects duplicate images using advanced fingerprinting technology. Upload multiple images and instantly discover which ones are duplicates with a stunning visual interface.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)

## ✨ Features

- 🎨 **Modern UI** - Stunning dark theme with glassmorphism effects and smooth animations
- 📤 **Drag & Drop** - Intuitive drag-and-drop file upload interface
- ⚡ **Fast Detection** - Advanced perceptual hashing algorithm for quick duplicate detection
- 🖼️ **Visual Comparison** - Side-by-side display of duplicate image pairs
- 📊 **Similarity Scores** - See exactly how similar duplicate pairs are
- 📱 **Responsive Design** - Works perfectly on desktop, tablet, and mobile devices

## 🚀 How It Works

The application uses **perceptual hashing** (pHash) to create a unique fingerprint for each image:

1. **Resize** - Images are reduced to 8x8 pixels
2. **Grayscale** - Converted to black and white
3. **Hash Generation** - Creates a 64-bit fingerprint based on pixel brightness
4. **Comparison** - Compares fingerprints to find duplicates (≤5 bit difference)

This technique can detect:
- ✅ Exact duplicates
- ✅ Resized images
- ✅ Slightly edited images
- ✅ Images with minor color adjustments

## 🌐 Live Demo

Deploy your own instance to Vercel with one click, or visit the live demo:

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/YOUR_USERNAME/duplicate-image-finder)

**Deployment Guide:** See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package manager)

## 🛠️ Installation

1. **Navigate to the project directory:**
   ```bash
   cd "C:\Users\3520  dell\.gemini\antigravity\scratch\duplicate-image-finder"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

1. **Start the application:**
   ```bash
   python app.py
   ```

2. **Open your browser:**
   Navigate to `http://localhost:5000`

3. **Upload images:**
   - Drag and drop images onto the upload zone, or
   - Click "Browse Files" to select images from your computer

4. **Find duplicates:**
   - Click the "Find Duplicates" button
   - View results with side-by-side comparisons

5. **Review results:**
   - Each duplicate pair shows similarity percentage
   - Click on images to view them in full size

## 📁 Project Structure

```
duplicate-image-finder/
├── app.py                  # Flask backend server
├── requirements.txt        # Python dependencies
├── static/
│   ├── index.html         # Main web interface
│   ├── style.css          # Styling and animations
│   └── script.js          # Interactive functionality
└── uploads/               # Temporary image storage (auto-created)
```

## 🎨 Technology Stack

**Backend:**
- Flask - Lightweight Python web framework
- Pillow (PIL) - Image processing library (lighter than OpenCV)
- NumPy - Numerical computing
- Vercel-compatible serverless architecture

**Frontend:**
- HTML5 - Semantic markup
- CSS3 - Modern styling with animations
- Vanilla JavaScript - Interactive functionality

## 🔒 Privacy

- Images are temporarily stored on the server during processing
- Files are only kept in memory for the current session
- Use the "Clear All" button to remove uploaded images
- No permanent storage or tracking

## 🎯 Use Cases

- 📸 **Photography** - Clean up photo libraries
- 💾 **Storage Management** - Free up disk space
- 🎨 **Digital Asset Management** - Organize image collections
- 📂 **Backup Verification** - Find redundant backups

## 🚀 Performance

- Processes images in real-time
- Handles multiple images simultaneously
- Lightweight algorithm (8x8 pixel hash)
- Minimal memory footprint

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

Built with ❤️ using modern web technologies and computer vision algorithms.

---

**Made with Flask and OpenCV** | **Powered by Perceptual Hashing**
