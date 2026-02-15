#!/usr/bin/env python3
"""
Batch Page Numbering Script - CUSTOMIZABLE VERSION
Easy configuration - all settings at the top!
"""

from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path

# ========================================
# CUSTOMIZE THESE SETTINGS
# ========================================

# FONT SETTINGS
FONT_SIZE = 44                         # Change this to make text bigger/smaller
TEXT_COLOR = "#FFFFFF"                  # Text color (white) - use hex code like #FF0000 for red

# BACKGROUND RECTANGLE SETTINGS
BG_COLOR = "#525151"                    # Background color (gray) - change to match your image
RECT_WIDTH = 80                         # Width of rectangle covering old number
RECT_HEIGHT = 40                        # Height of rectangle covering old number

# POSITION SETTINGS (distance from edges)
DISTANCE_FROM_BOTTOM = 10               # How far from bottom edge (in pixels)
HORIZONTAL_CENTER = True                # True = center horizontally, False = use DISTANCE_FROM_LEFT
DISTANCE_FROM_LEFT = 0                  # Only used if HORIZONTAL_CENTER = False

# TEXT POSITION FINE-TUNING (adjust if text not centered perfectly)
TEXT_OFFSET_X = 0                       # Move text left/right (+/- pixels)
TEXT_OFFSET_Y = -20                       # Move text up/down (+/- pixels)

# OUTPUT QUALITY
JPEG_QUALITY = 95                       # 1-100 (higher = better quality, larger file)

# ========================================
# NO NEED TO EDIT BELOW THIS LINE
# ========================================

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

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
    # Open image and convert to RGB
    img = Image.open(input_path)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    draw = ImageDraw.Draw(img)
    width, height = img.size
    
    # Convert hex colors to RGB
    bg_rgb = hex_to_rgb(BG_COLOR)
    text_rgb = hex_to_rgb(TEXT_COLOR)
    
    # Calculate rectangle position
    if HORIZONTAL_CENTER:
        x_center = width // 2
        rect_x1 = x_center - RECT_WIDTH // 2
        rect_x2 = x_center + RECT_WIDTH // 2
    else:
        rect_x1 = DISTANCE_FROM_LEFT
        rect_x2 = DISTANCE_FROM_LEFT + RECT_WIDTH
        x_center = rect_x1 + RECT_WIDTH // 2
    
    y_bottom = height - DISTANCE_FROM_BOTTOM
    rect_y1 = y_bottom - RECT_HEIGHT
    rect_y2 = y_bottom
    
    # Draw rectangle to cover old number
    draw.rectangle([rect_x1, rect_y1, rect_x2, rect_y2], fill=bg_rgb)
    
    # Add new page number
    text = str(new_page_number)
    
    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center text in the rectangle (with optional offset)
    text_x = x_center - text_width // 2 + TEXT_OFFSET_X
    text_y = y_bottom - RECT_HEIGHT // 2 - text_height // 2 + TEXT_OFFSET_Y
    
    draw.text((text_x, text_y), text, font=font, fill=text_rgb)
    
    # Save processed image
    img.save(output_path, 'JPEG', quality=JPEG_QUALITY)
    print(f"✓ Processed: {os.path.basename(input_path)} → Page {new_page_number}")

def main():
    """Main processing function"""
    script_dir = Path(__file__).parent
    input_dir = script_dir / "input"
    output_dir = script_dir / "output"
    
    input_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)
    
    # Try to find a suitable font
    font = None
    font_paths = [
        "/usr/share/fonts/TTF/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/TTF/Arial.ttf",
        script_dir / "Montserrat-Regular.ttf",
    ]
    
    for font_path in font_paths:
        font_path = Path(font_path)
        if font_path.exists() and font_path.stat().st_size > 0:
            try:
                font = ImageFont.truetype(str(font_path), FONT_SIZE)
                print(f"✓ Using font: {font_path.name}")
                break
            except:
                continue
    
    if font is None:
        print("⚠ Using default font")
        font = ImageFont.load_default()
    
    # Display current settings
    print(f"\n⚙️  CURRENT SETTINGS:")
    print(f"   Font size: {FONT_SIZE}pt")
    print(f"   Text color: {TEXT_COLOR}")
    print(f"   Background: {BG_COLOR}")
    print(f"   Rectangle: {RECT_WIDTH}x{RECT_HEIGHT}px")
    print(f"   Position: {'Center' if HORIZONTAL_CENTER else f'{DISTANCE_FROM_LEFT}px from left'}, {DISTANCE_FROM_BOTTOM}px from bottom")
    
    # Get page mapping
    mapping = get_page_mapping()
    
    # Find all JPEG files
    image_files = list(input_dir.glob("*.jpg")) + list(input_dir.glob("*.jpeg"))
    
    if not image_files:
        print(f"\n❌ No JPEG files found in: {input_dir}")
        return
    
    print(f"\n🚀 Processing {len(image_files)} images...\n")
    
    processed = 0
    skipped = 0
    
    for img_path in sorted(image_files):
        filename = img_path.stem
        try:
            file_number = int(filename)
        except ValueError:
            print(f"⚠ Skipped (invalid filename): {img_path.name}")
            skipped += 1
            continue
        
        if file_number not in mapping:
            print(f"⚠ Skipped (not in sequence): {img_path.name}")
            skipped += 1
            continue
        
        new_page_number = mapping[file_number]
        output_path = output_dir / f"{new_page_number}.jpg"
        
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
    print(f"\n📁 Output: {output_dir}")

if __name__ == "__main__":
    main()
