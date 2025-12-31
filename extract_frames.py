#!/usr/bin/env python3
"""
Extract frames from a video file at regular intervals.
This helps identify frames containing code that can be extracted.
"""

import cv2
import os
import sys
import argparse
from pathlib import Path


def extract_frames(video_path, output_dir="frames", interval=2):
    """
    Extract frames from video at specified intervals.
    
    Args:
        video_path: Path to the video file
        output_dir: Directory to save extracted frames
        interval: Extract every N seconds (default: 2 seconds)
    """
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    # Open video file
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print(f"Error: Could not open video file {video_path}")
        return
    
    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total_frames / fps
    
    print(f"Video Info:")
    print(f"  FPS: {fps}")
    print(f"  Total frames: {total_frames}")
    print(f"  Duration: {duration:.2f} seconds")
    print(f"  Extracting every {interval} seconds...")
    
    frame_interval = int(fps * interval)
    frame_count = 0
    saved_count = 0
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            break
        
        # Save frame at specified intervals
        if frame_count % frame_interval == 0:
            timestamp = frame_count / fps
            filename = f"frame_{saved_count:04d}_t{timestamp:.2f}s.jpg"
            filepath = os.path.join(output_dir, filename)
            cv2.imwrite(filepath, frame)
            saved_count += 1
            print(f"Saved: {filename} (timestamp: {timestamp:.2f}s)")
        
        frame_count += 1
    
    cap.release()
    print(f"\nExtraction complete!")
    print(f"Total frames extracted: {saved_count}")
    print(f"Frames saved to: {output_dir}/")


def main():
    parser = argparse.ArgumentParser(
        description="Extract frames from video at regular intervals"
    )
    parser.add_argument(
        "video_path",
        help="Path to the video file"
    )
    parser.add_argument(
        "-o", "--output",
        default="frames",
        help="Output directory for frames (default: frames)"
    )
    parser.add_argument(
        "-i", "--interval",
        type=float,
        default=2.0,
        help="Extract frame every N seconds (default: 2.0)"
    )
    
    args = parser.parse_args()
    
    if not os.path.exists(args.video_path):
        print(f"Error: Video file not found: {args.video_path}")
        sys.exit(1)
    
    extract_frames(args.video_path, args.output, args.interval)


if __name__ == "__main__":
    main()

