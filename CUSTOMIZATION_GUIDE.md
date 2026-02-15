# 🎨 CUSTOMIZATION GUIDE

## Quick Start
Open `process_pages_customizable.py` in any text editor and edit the settings at the top!

## 📝 All Customization Options

### 1️⃣ FONT SIZE
```python
FONT_SIZE = 24
```
- Change to make text bigger or smaller
- Examples: `18` (smaller), `30` (bigger), `36` (very big)

### 2️⃣ TEXT COLOR
```python
TEXT_COLOR = "#FFFFFF"
```
- Current: White
- Examples:
  - `"#000000"` = Black
  - `"#FF0000"` = Red
  - `"#0000FF"` = Blue
  - `"#FFD700"` = Gold

### 3️⃣ BACKGROUND COLOR
```python
BG_COLOR = "#666666"
```
- Current: Medium gray (#666666)
- To match your exact background:
  - Use a color picker tool on your image
  - Or try these common grays:
    - `"#333333"` = Dark gray
    - `"#666666"` = Medium gray (current)
    - `"#999999"` = Light gray
    - `"#424242"` = Very dark gray

### 4️⃣ RECTANGLE SIZE (covers old number)
```python
RECT_WIDTH = 80
RECT_HEIGHT = 40
```
- Make WIDER if old numbers are spread out: `RECT_WIDTH = 100`
- Make TALLER if numbers are big: `RECT_HEIGHT = 50`
- Make smaller if covering too much: `RECT_WIDTH = 60`, `RECT_HEIGHT = 30`

### 5️⃣ POSITION FROM BOTTOM
```python
DISTANCE_FROM_BOTTOM = 10
```
- Current: 10 pixels from bottom edge
- Move UP (closer to content): `DISTANCE_FROM_BOTTOM = 5`
- Move DOWN (more space): `DISTANCE_FROM_BOTTOM = 20`

### 6️⃣ HORIZONTAL POSITION
```python
HORIZONTAL_CENTER = True
```
- `True` = Center horizontally (current)
- `False` = Position from left edge (then use DISTANCE_FROM_LEFT)

```python
DISTANCE_FROM_LEFT = 0
```
- Only works when `HORIZONTAL_CENTER = False`
- Example: `DISTANCE_FROM_LEFT = 50` puts it 50px from left edge

### 7️⃣ FINE-TUNE TEXT POSITION
```python
TEXT_OFFSET_X = 0    # Move left/right
TEXT_OFFSET_Y = 0    # Move up/down
```
- If text is slightly off-center, adjust these:
  - Move right: `TEXT_OFFSET_X = 5`
  - Move left: `TEXT_OFFSET_X = -5`
  - Move up: `TEXT_OFFSET_Y = -3`
  - Move down: `TEXT_OFFSET_Y = 3`

### 8️⃣ OUTPUT QUALITY
```python
JPEG_QUALITY = 95
```
- Range: 1-100
- `95` = Very high quality (current, recommended)
- `100` = Maximum quality (larger files)
- `85` = Good quality, smaller files

---

## 🎯 COMMON CUSTOMIZATIONS

### Make it look exactly like the original bar
1. Use a color picker on your image to get exact hex color
2. Set `BG_COLOR = "#your_exact_color"`
3. Adjust `RECT_HEIGHT` to match bar height

### Different font size
```python
FONT_SIZE = 28  # Bigger
FONT_SIZE = 20  # Smaller
```

### Position in corner instead of center
```python
HORIZONTAL_CENTER = False
DISTANCE_FROM_LEFT = 20
DISTANCE_FROM_BOTTOM = 20
```

### Black text on white background
```python
TEXT_COLOR = "#000000"
BG_COLOR = "#FFFFFF"
```

---

## 🔧 HOW TO USE

1. **Edit settings** in `process_pages_customizable.py` (top section)
2. **Clear output folder**: `rm output/*`
3. **Run script**: `./process_pages_customizable.py`
4. **Check one image** to see if settings are good
5. If not perfect, adjust settings and repeat

---

## 💡 PRO TIP: Test First!

Test on just a few images first:
```bash
# Move most images temporarily
mkdir temp_backup
mv input/{1..200}.jpg temp_backup/

# Run script (only processes remaining images)
./process_pages_customizable.py

# Check the output
# If good, move images back and run again
mv temp_backup/* input/
rmdir temp_backup
rm output/*
./process_pages_customizable.py
```

---

## 📊 FINDING YOUR EXACT COLOR

### Method 1: Use GIMP (Free)
1. Open your image in GIMP
2. Click the eyedropper tool
3. Click on the background bar
4. Look at the color hex code in the color dialog

### Method 2: Use online tool
1. Upload image to https://imagecolorpicker.com
2. Click on the gray bar
3. Copy the hex code

### Method 3: Common values from your sample
Based on your image, the bar is likely:
- `"#424242"` (very dark gray)
- `"#3E3E3E"` (darker)
- `"#4A4A4A"` (slightly lighter)

Try these and see which matches best!
