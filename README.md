# Extract Code from Video and Rebuild Project

This guide will help you extract code from a video file and use AI assistance to rebuild the entire project.

## Overview

The process involves:
1. **Extracting frames/text from video** - Capture screenshots or use OCR to extract code
2. **Organizing extracted code** - Save code snippets in a structured format
3. **Using AI to rebuild** - Provide the extracted code to AI to generate the complete project

## Method 1: Manual Frame Extraction (Recommended for accuracy)

### Step 1: Extract Frames from Video
Use the provided Python script to extract frames at regular intervals:

```bash
python extract_frames.py your_video.mp4
```

This will create a `frames/` directory with screenshots.

### Step 2: Review and Extract Code
1. Open the `frames/` directory
2. Identify frames containing code
3. Copy the code manually or use OCR tools

### Step 3: Save Code Snippets
Create text files for each code snippet you find, or use the `organize_code.py` script.

## Setup (First Time)

### Step 1: Create Virtual Environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

Or use the automated setup script:
```bash
chmod +x setup.sh
./setup.sh
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note**: Always activate the virtual environment before running scripts:
```bash
source venv/bin/activate
```

## Method 2: Automated OCR Extraction

### Step 1: Install Tesseract OCR
Tesseract OCR must be installed separately:

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

**Windows:**
Download from: https://github.com/UB-Mannheim/tesseract/wiki

### Step 2: Install Python Dependencies
(Already done in Setup above)

### Step 3: Run OCR Extraction
```bash
python extract_code_ocr.py your_video.mp4
```

This will:
- Extract frames from the video
- Use OCR to detect and extract text/code
- Save extracted code to `extracted_code/` directory

**Note**: OCR accuracy depends on video quality. For best results, use Method 1 (manual extraction) or ensure the video has clear, readable code.

## Method 3: Screen Recording Analysis

If you have a screen recording:
1. Use video editing software to pause at code sections
2. Take screenshots of code blocks
3. Save them in a folder
4. Use OCR tools or manually transcribe

## Using AI to Rebuild the Project

Once you have extracted code snippets:

1. **Share the code with AI** (like me!):
   - Paste code snippets
   - Describe what the project does
   - Share any file structure you noticed

2. **AI will help you**:
   - Organize the code into proper file structure
   - Fill in missing pieces
   - Set up dependencies
   - Create configuration files
   - Build and test the project

## Quick Start

1. **Setup environment** (first time only):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
   Or run: `./setup.sh`

2. **Activate virtual environment** (each time you work):
   ```bash
   source venv/bin/activate
   ```

3. Place your video file in this directory

4. Run: `python extract_frames.py your_video.mp4`

5. Review frames in `frames/` directory

6. Share extracted code with AI assistant

7. AI will help rebuild the complete project

## Tips

- **For best results**: Extract code manually from key frames
- **For speed**: Use OCR but verify accuracy
- **For complex projects**: Extract code in logical sections (frontend, backend, config, etc.)
- **Include context**: Note what framework/library is being used
- **Share file structure**: If you see file paths in the video, include them

