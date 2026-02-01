#!/bin/bash

# process_images.sh - Image Standardization Workflow
# 
# Usage: ./process_images.sh
# 
# This script processes images from 'images/raw' and saves optimized versions to 'images/fondos'.
# It performs the following operations:
# 1. Resize to max 800px width (maintaining aspect ratio).
# 2. Convert to Grayscale (Black & White).
# 3. Convert to JPG format.
# 4. Standardize filename based on the slug provided in the filename (user must name raw files like 'slug.ext').

RAW_DIR="images/raw"
OUT_DIR="images/fondos"

# Ensure output directory exists
mkdir -p "$OUT_DIR"

echo "Starting image processing..."
echo "Source: $RAW_DIR"
echo "Destination: $OUT_DIR"
echo "-----------------------------------"

# Check if ImageMagick is installed
if ! command -v convert &> /dev/null; then
    echo "Error: ImageMagick is not installed. Please install it (e.g., sudo apt install imagemagick)."
    exit 1
fi

# Process each image in the raw directory
# Looks for jpg, jpeg, png, webp
find "$RAW_DIR" -type f \( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.webp" \) | while read img; do
    
    filename=$(basename "$img")
    name_without_ext="${filename%.*}"
    
    # Target filename (always jpg)
    target="$OUT_DIR/${name_without_ext}.jpg"
    
    echo "Processing: $filename -> ${name_without_ext}.jpg"
    
    # ImageMagick command:
    # -resize 800x> : Resize to width 800px only if larger, maintain aspect ratio.
    # -colorspace Gray : Convert to grayscale.
    # -quality 85 : Set JPEG quality.
    convert "$img" -resize "800x>" -colorspace Gray -quality 85 "$target"
    
    if [ $? -eq 0 ]; then
        echo "  [OK] Saved."
    else
        echo "  [ERROR] Failed to convert $filename"
    fi

done

echo "-----------------------------------"
echo "Processing complete."
