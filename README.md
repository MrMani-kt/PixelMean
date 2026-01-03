# PixelMean: Image-to-Excel Converter 🎨📊

A Python-based tool that transforms digital images into colorful Excel spreadsheets. It processes images by calculating the average color of pixel blocks and mapping them to Excel cell background colors.

## 🚀 How It Works
1. **Color Averaging:** The script divides the image into 10x10 pixel blocks.
2. **Mean Calculation:** It calculates the average RGB value for each block to ensure a smooth transition.
3. **Quantization:** It applies a quantization step to simplify the color palette.
4. **Excel Mapping:** It converts RGB values to Hex format (AARRGGBB) and fills corresponding Excel cells using `openpyxl`.

## 📦 Prerequisites
Make sure you have Python installed, then install the required libraries:
```bash
pip install pillow openpyxl