#!/bin/bash
# Setup script for Arch Linux

echo "🔧 Setting up Page Numbering Tool..."
echo ""

# Install Python and Pillow
echo "📦 Installing dependencies..."
sudo pacman -S --needed python python-pillow

# Download Montserrat font
echo "📥 Downloading Montserrat font..."
wget -q "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat-Regular.ttf" -O Montserrat-Regular.ttf

if [ -f "Montserrat-Regular.ttf" ]; then
    echo "✅ Font downloaded successfully!"
else
    echo "❌ Font download failed. Please download manually from:"
    echo "   https://fonts.google.com/specimen/Montserrat"
fi

# Make script executable
chmod +x process_pages.py

# Create input/output directories
mkdir -p input output

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 NEXT STEPS:"
echo "   1. Put all your JPEG files (1.jpg, 2.jpg, ... 207.jpg) in the 'input' folder"
echo "   2. Run: ./process_pages.py"
echo "   3. Get numbered images from 'output' folder"
echo ""
