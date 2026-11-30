#!/usr/bin/env python3
"""
Create synthetic blurred dataset for full-reference evaluation (PSNR/SSIM).
Applies Gaussian blur to sharp images → saves to dataset/blurred/
"""
import os
import cv2
import numpy as np
from pathlib import Path

CURATED_DIR = Path("dataset/curated")
BLURRED_DIR = Path("dataset/blurred")
BLURRED_DIR.mkdir(parents=True, exist_ok=True)

# Gaussian blur sigma (as per your plan: σ=1.5)
SIGMA = 1.5
KERNEL_SIZE = (0, 0)  # auto from sigma

def main():
    exts = {".png", ".jpg", ".jpeg", ".tif", ".tiff"}
    images = [f for f in CURATED_DIR.iterdir() if f.suffix.lower() in exts]
    
    print(f"Processing {len(images)} images with Gaussian blur (σ={SIGMA})...\n")
    
    for img_path in images:
        img = cv2.imread(str(img_path), cv2.IMREAD_GRAYSCALE)
        if img is None:
            print(f"✗ Failed to read: {img_path.name}")
            continue
        
        # Apply Gaussian blur
        blurred = cv2.GaussianBlur(img, KERNEL_SIZE, SIGMA)
        
        # Save blurred version (same name, PNG for lossless)
        out_name = img_path.stem + "_blur.png"
        out_path = BLURRED_DIR / out_name
        cv2.imwrite(str(out_path), blurred)
        
        # Also save original as PNG for consistency
        orig_out = BLURRED_DIR / (img_path.stem + "_orig.png")
        cv2.imwrite(str(orig_out), img)
        
        print(f"✓ {img_path.name} → {out_name}")
    
    print(f"\nDone. Blurred pairs saved to {BLURRED_DIR}/")
    print("Each image now has: *_orig.png (ground truth) and *_blur.png (degraded)")

if __name__ == "__main__":
    main()