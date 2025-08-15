# Video Summary Backend

This backend service processes videos to extract text from both audio (using Whisper) and visual content (using Tesseract OCR).

## Prerequisites

1. Python 3.8 or higher
2. FFmpeg
3. Tesseract OCR

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install FFmpeg

- **Windows**:
  1. Download FFmpeg from https://ffmpeg.org/download.html
  2. Extract the downloaded zip file
  3. Add the `bin` folder to your system's PATH environment variable

### 3. Install Tesseract OCR

- **Windows**:
  1. Download the installer from https://github.com/UB-Mannheim/tesseract/wiki
  2. Run the installer
  3. During installation, make sure to check "Add to PATH"
  4. After installation, restart your terminal/IDE

## Usage

The backend provides an API endpoint for processing videos. It will:

1. Download the video
2. Extract audio and frames
3. Run speech-to-text using Whisper
4. Run OCR on video frames using Tesseract

## Troubleshooting

If you encounter the error "tesseract is not installed or it's not in your PATH":

1. Verify Tesseract is installed by running `tesseract --version` in your terminal
2. If not found, ensure Tesseract is properly installed and added to your PATH
3. You may need to restart your terminal/IDE after installation
