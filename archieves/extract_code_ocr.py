#!/usr/bin/env python3
"""
Extract code from video using OCR (Optical Character Recognition).
This script extracts frames and uses OCR to detect and extract code/text.
"""

import cv2
import os
import sys
import argparse
from pathlib import Path

try:
    import pytesseract
    from PIL import Image
    OCR_AVAILABLE = True
    
    # Check if Tesseract is installed
    try:
        pytesseract.get_tesseract_version()
    except Exception:
        OCR_AVAILABLE = False
        print("Warning: Tesseract OCR is not installed or not in PATH.")
        print("Install with:")
        print("  macOS: brew install tesseract")
        print("  Linux: sudo apt-get install tesseract-ocr")
        print("  Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
except ImportError:
    OCR_AVAILABLE = False
    print("Warning: pytesseract and PIL not installed. Install with: pip install pytesseract pillow")


def extract_code_with_ocr(video_path, output_dir="extracted_code", interval=3):
    """
    Extract code from video using OCR.
    
    Args:
        video_path: Path to the video file
        output_dir: Directory to save extracted code
        interval: Extract every N seconds
    """
    if not OCR_AVAILABLE:
        print("Error: OCR dependencies not installed.")
        print("Install with: pip install pytesseract pillow")
        print("Also install Tesseract OCR: https://github.com/tesseract-ocr/tesseract")
        return
    
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    # Open video file
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print(f"Error: Could not open video file {video_path}")
        return
    
    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(fps * interval)
    
    print(f"Extracting code from video...")
    print(f"Processing every {interval} seconds...")
    
    frame_count = 0
    saved_count = 0
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            break
        
        # Process frame at specified intervals
        if frame_count % frame_interval == 0:
            timestamp = frame_count / fps
            
            # Convert BGR to RGB for PIL
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(frame_rgb)
            
            # Extract text using OCR
            try:
                # Check Tesseract availability before processing
                pytesseract.get_tesseract_version()
                extracted_text = pytesseract.image_to_string(pil_image)
                
                # Check if text looks like code (contains common code patterns)
                code_indicators = ['function', 'def ', 'class ', 'import ', 'const ', 'let ', 
                                 'var ', 'return', '{', '}', '()', '=>', '=', ';']
                
                if any(indicator in extracted_text for indicator in code_indicators):
                    filename = f"code_{saved_count:04d}_t{timestamp:.2f}s.txt"
                    filepath = os.path.join(output_dir, filename)
                    
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(f"Timestamp: {timestamp:.2f}s\n")
                        f.write("=" * 50 + "\n")
                        f.write(extracted_text)
                    
                    saved_count += 1
                    print(f"Extracted code at {timestamp:.2f}s -> {filename}")
            except Exception as e:
                error_msg = str(e)
                if "tesseract" in error_msg.lower() or "not found" in error_msg.lower():
                    print(f"Error processing frame at {timestamp:.2f}s: Tesseract OCR not found.")
                    print("Install Tesseract:")
                    print("  macOS: brew install tesseract")
                    print("  Linux: sudo apt-get install tesseract-ocr")
                    print("Then restart the script.")
                    break  # Stop processing if Tesseract is missing
                else:
                    print(f"Error processing frame at {timestamp:.2f}s: {e}")
        
        frame_count += 1
    
    cap.release()
    print(f"\nExtraction complete!")
    print(f"Total code snippets extracted: {saved_count}")
    print(f"Code saved to: {output_dir}/")
    print(f"\nReview the extracted code files and share them with AI to rebuild the project.")


def main():
    parser = argparse.ArgumentParser(
        description="Extract code from video using OCR"
    )
    parser.add_argument(
        "video_path",
        help="Path to the video file"
    )
    parser.add_argument(
        "-o", "--output",
        default="extracted_code",
        help="Output directory for extracted code (default: extracted_code)"
    )
    parser.add_argument(
        "-i", "--interval",
        type=float,
        default=3.0,
        help="Extract code every N seconds (default: 3.0)"
    )
    
    args = parser.parse_args()
    
    if not os.path.exists(args.video_path):
        print(f"Error: Video file not found: {args.video_path}")
        sys.exit(1)
    
    extract_code_with_ocr(args.video_path, args.output, args.interval)


if __name__ == "__main__":
    main()

