#!/bin/bash
# Download Montserrat font (alternative methods)

echo "📥 Downloading Montserrat Regular font..."

# Try method 1: Direct download
curl -L "https://github.com/JulietaUla/Montserrat/raw/master/fonts/ttf/Montserrat-Regular.ttf" -o Montserrat-Regular.ttf

if [ -f "Montserrat-Regular.ttf" ] && [ -s "Montserrat-Regular.ttf" ]; then
    echo "✅ Font downloaded successfully!"
    ls -lh Montserrat-Regular.ttf
else
    echo "❌ Download failed. Trying alternative..."
    
    # Method 2: Use git
    git clone --depth 1 https://github.com/JulietaUla/Montserrat.git temp_font
    cp temp_font/fonts/ttf/Montserrat-Regular.ttf .
    rm -rf temp_font
    
    if [ -f "Montserrat-Regular.ttf" ] && [ -s "Montserrat-Regular.ttf" ]; then
        echo "✅ Font downloaded successfully!"
    else
        echo "❌ Still failed. Manual download needed."
        echo ""
        echo "Please download manually:"
        echo "1. Visit: https://fonts.google.com/specimen/Montserrat"
        echo "2. Click 'Download family'"
        echo "3. Extract and copy 'Montserrat-Regular.ttf' to this folder"
    fi
fi
