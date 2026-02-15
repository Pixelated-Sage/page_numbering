#!/usr/bin/env python3
"""
Batch Page Numbering Script
Covers old page numbers and adds new ones with custom sequence
"""

from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path

# Configuration
MONTSERRAT_FONT = "Montserrat-Regular.ttf"  # Put this in same folder
FONT_SIZE = 24
TEXT_COLOR = (255, 255, 255)  # White
BG_COLOR = (66, 66, 66)  # Dark gray matching the bottom bar

# Sequence mapping: filename_number -> new_page_number
def get_page_mapping():
    """Generate the mapping according to the sequence"""
    mapping = {}
    page_counter = 1
    
    # Sequence 1: Files 48-120 → Pages 1-73
    for file_num in range(48, 121):
        mapping[file_num] = page_counter
        page_counter += 1
    
    # Sequence 2: Files 179-207 → Pages 74-102
    for file_num in range(179, 208):
        mapping[file_num] = page_counter
        page_counter += 1
    
    # Sequence 3: Files 1-47 → Pages 103-149
    for file_num in range(1, 48):
        mapping[file_num] = page_counter
        page_counter += 1
    
    # Sequence 4: Files 121-178 → Pages 150-207
    for file_num in range(121, 179):
        mapping[file_num] = page_counter
        page_counter += 1
    
    return mapping

def process_image(input_path, output_path, new_page_number, font):
    """Process a single image: cover old number and add new one"""
    # Open image
    img = Image.open(input_path)
    
    # Convert to RGB if not already (fixes grayscale images)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    draw = ImageDraw.Draw(img)
    
    # Image dimensions
    width, height = img.size
    
    # Position for the number (bottom center)
    # Based on the sample, number is centered at bottom in the gray bar
    
    # Calculate text size to cover old number properly
    # We'll create a rectangle that's wide enough to cover typical 1-3 digit numbers
    rect_width = 80  # Wide enough for up to 3 digits
    rect_height = 40  # Tall enough to cover the number
    
    # Position rectangle at bottom center
    x_center = width // 2
    y_bottom = height - 10  # 10px from bottom (adjust if needed)
    
    rect_x1 = x_center - rect_width // 2
    rect_y1 = y_bottom - rect_height
    rect_x2 = x_center + rect_width // 2
    rect_y2 = y_bottom
    
    # Draw rectangle to cover old number
    draw.rectangle([rect_x1, rect_y1, rect_x2, rect_y2], fill=BG_COLOR)
    
    # Add new page number
    text = str(new_page_number)
    
    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center text in the rectangle
    text_x = x_center - text_width // 2
    text_y = y_bottom - rect_height // 2 - text_height // 2
    
    draw.text((text_x, text_y), text, font=font, fill=TEXT_COLOR)
    
    # Save processed image
    img.save(output_path, 'JPEG', quality=95)
    print(f"✓ Processed: {os.path.basename(input_path)} → Page {new_page_number}")

def main():
    """Main processing function"""
    # Get current directory
    script_dir = Path(__file__).parent
    input_dir = script_dir / "input"
    output_dir = script_dir / "output"
    
    # Create directories if they don't exist
    input_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)
    
    # Try to load Montserrat font
    font_path = script_dir / MONTSERRAT_FONT
    font = None
    
    if font_path.exists():
        try:
            font = ImageFont.truetype(str(font_path), FONT_SIZE)
            print(f"✓ Using Montserrat Regular font")
        except Exception as e:
            print(f"⚠ Warning: Could not load Montserrat font: {e}")
    
    # Fallback to system fonts if Montserrat not available
    if font is None:
        print(f"⚠ Montserrat font not found, trying system fonts...")
        fallback_fonts = [
            "/usr/share/fonts/TTF/DejaVuSans.ttf",
            "/usr/share/fonts/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/TTF/Arial.ttf",
        ]
        
        for fallback in fallback_fonts:
            if Path(fallback).exists():
                try:
                    font = ImageFont.truetype(fallback, FONT_SIZE)
                    print(f"✓ Using fallback font: {Path(fallback).name}")
                    break
                except:
                    continue
    
    # If still no font, use default
    if font is None:
        print(f"⚠ No TrueType fonts found, using default font")
        font = ImageFont.load_default()
        print(f"   NOTE: Install Montserrat for better results!")
        print(f"   Run: ./download_font.sh")
    
    # Get page mapping
    mapping = get_page_mapping()
    
    # Find all JPEG files in input directory
    image_files = list(input_dir.glob("*.jpg")) + list(input_dir.glob("*.jpeg")) + \
                  list(input_dir.glob("*.JPG")) + list(input_dir.glob("*.JPEG"))
    
    if not image_files:
        print(f"❌ No JPEG files found in: {input_dir}")
        print(f"   Please put your images in the 'input' folder!")
        return
    
    print(f"\n🚀 Starting processing of {len(image_files)} images...")
    print(f"   Input:  {input_dir}")
    print(f"   Output: {output_dir}\n")
    
    processed = 0
    skipped = 0
    
    # Process each image
    for img_path in sorted(image_files):
        # Extract number from filename (e.g., "42.jpg" → 42)
        filename = img_path.stem
        try:
            file_number = int(filename)
        except ValueError:
            print(f"⚠ Skipped (invalid filename): {img_path.name}")
            skipped += 1
            continue
        
        # Get new page number from mapping
        if file_number not in mapping:
            print(f"⚠ Skipped (not in sequence): {img_path.name}")
            skipped += 1
            continue
        
        new_page_number = mapping[file_number]
        
        # Output filename
        output_path = output_dir / f"{new_page_number}.jpg"
        
        # Process the image
        try:
            process_image(img_path, output_path, new_page_number, font)
            processed += 1
        except Exception as e:
            print(f"❌ Error processing {img_path.name}: {e}")
            skipped += 1
    
    print(f"\n✅ DONE!")
    print(f"   Processed: {processed} images")
    if skipped > 0:
        print(f"   Skipped:   {skipped} images")
    print(f"\n   Output files saved in: {output_dir}")

if __name__ == "__main__":
    main()
