#!/usr/bin/env python3
"""
Download full-resolution lunar crater images from NASA Moonscapes gallery.
Extracts direct image URLs and downloads without resize parameters.
"""
import os
import re
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup

GALLERY_URL = "https://science.nasa.gov/moon/image-galleries/moonscapes/"
OUT_DIR = "dataset/raw"
os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
}

def get_gallery_image_urls():
    """Extract all image URLs from the Moonscapes gallery page."""
    resp = requests.get(GALLERY_URL, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    
    # Find all <img> tags with NASA asset URLs
    urls = []
    for img in soup.find_all("img", src=True):
        src = img["src"]
        if "assets.science.nasa.gov/dynamicimage" in src:
            # Remove resize parameters (?w=...&h=...&fit=clip) to get full-res
            clean_url = src.split("?")[0]
            urls.append(clean_url)
    
    # Deduplicate while preserving order
    seen = set()
    unique_urls = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            unique_urls.append(u)
    return unique_urls


def download_image(url, out_dir):
    """Download a single image with a clean filename."""
    try:
        # Extract filename from URL path
        parsed = urlparse(url)
        fname = os.path.basename(parsed.path)
        # Ensure extension
        if not fname.lower().endswith((".png", ".jpg", ".jpeg", ".tif", ".tiff")):
            fname += ".png"
        
        out_path = os.path.join(out_dir, fname)
        
        # Skip if already downloaded
        if os.path.exists(out_path):
            print(f"⊘ Exists: {fname}")
            return True
        
        # Download
        r = requests.get(url, headers=HEADERS, timeout=60, stream=True)
        r.raise_for_status()
        
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
        
        size_mb = os.path.getsize(out_path) / (1024 * 1024)
        print(f"✓ {fname} ({size_mb:.1f} MB)")
        return True
        
    except Exception as e:
        print(f"✗ Failed: {url} — {e}")
        return False


def main():
    print("Fetching NASA Moonscapes gallery...")
    urls = get_gallery_image_urls()
    print(f"Found {len(urls)} unique full-res image URLs\n")
    
    success = 0
    for url in urls:
        if download_image(url, OUT_DIR):
            success += 1
    
    print(f"\nDone: {success}/{len(urls)} images downloaded to {OUT_DIR}/")


if __name__ == "__main__":
    main()