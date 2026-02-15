# Page Numbering Tool - Quick Start

## 🚀 FAST SETUP (Arch Linux)

### Step 1: Run Setup
```bash
chmod +x setup.sh
./setup.sh
```

This will:
- Install Python + Pillow library
- Download Montserrat Regular font
- Create input/output folders

### Step 2: Add Your Images
```bash
# Put all your JPEGs in the input folder
# Files should be named: 1.jpg, 2.jpg, 3.jpg ... 207.jpg
cp /path/to/your/images/*.jpg input/
```

### Step 3: Process Images
```bash
./process_pages.py
```

### Step 4: Get Results
```bash
# Your numbered images are in the 'output' folder
ls output/
```

---

## 📊 SEQUENCE MAPPING

The script applies this exact sequence:

| Original Files | → | New Page Numbers |
|---------------|---|------------------|
| 48-120        | → | 1-73             |
| 179-207       | → | 74-102           |
| 1-47          | → | 103-149          |
| 121-178       | → | 150-207          |

---

## ⚙️ CONFIGURATION

Edit `process_pages.py` if you need to adjust:
- `FONT_SIZE = 24` - Change font size
- `TEXT_COLOR = (255, 255, 255)` - White color (R, G, B)
- `BG_COLOR = (66, 66, 66)` - Gray background color
- Rectangle size/position in `process_image()` function

---

## 🐛 TROUBLESHOOTING

**Font not found?**
```bash
# Manual download:
wget https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat-Regular.ttf
```

**Pillow not installed?**
```bash
sudo pacman -S python-pillow
# OR
pip install --user Pillow
```

**Number position wrong?**
Edit these values in `process_pages.py`:
- `rect_width = 80` - Width of covering rectangle
- `rect_height = 40` - Height of covering rectangle  
- `y_bottom = height - 10` - Distance from bottom edge

---

## ⏱️ PERFORMANCE

Expected processing time for 207 images:
- **~1-2 minutes** on average hardware

---

## 📁 OUTPUT

Output files are named by their NEW page numbers:
- `output/1.jpg` (was 48.jpg)
- `output/2.jpg` (was 49.jpg)
- `output/74.jpg` (was 179.jpg)
- etc.

Quality: 95% JPEG (high quality, minimal file size increase)
