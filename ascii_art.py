#!/usr/bin/env python3
"""
ASCII Art Generator
Convert images to ASCII art in the terminal.

Usage:
    python ascii_art.py <image_path> [width]

Arguments:
    image_path  Path to the input image file
    width       Optional output width in characters (default: 80)

Dependencies:
    Pillow (PIL) - Install with: pip install Pillow
"""

import sys
try:
    from PIL import Image  # type: ignore
except ImportError:
    sys.exit("Error: Pillow library not found. Please install it using: pip install Pillow")

# ASCII characters from darkest to lightest
ASCII_CHARS = "@%#*+=-:. "

def resize_image(image, new_width=80):
    """Resize image while maintaining aspect ratio (adjusted for character height)"""
    width, height = image.size
    ratio = height / width / 1.65  # Adjust for terminal character aspect ratio
    new_height = int(new_width * ratio)
    resized_image = image.resize((new_width, new_height))
    return resized_image

def grayify(image):
    """Convert image to grayscale"""
    return image.convert("L")

def pixels_to_ascii(image):
    """Map each pixel to an ASCII character"""
    pixels = image.getdata()
    ascii_str = ""
    for pixel in pixels:
        # Map 0-255 to 0-9 (length of ASCII_CHARS)
        index = pixel * len(ASCII_CHARS) // 256
        ascii_str += ASCII_CHARS[index]
    return ascii_str

def main(image_path, new_width=80):
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"Unable to open image file {image_path}.")
        print(e)
        return

    # Process image
    image = resize_image(image, new_width)
    image = grayify(image)
    ascii_str = pixels_to_ascii(image)

    # Format ascii string into lines
    img_width = image.width
    ascii_str_len = len(ascii_str)
    ascii_img = ""
    for i in range(0, ascii_str_len, img_width):
        ascii_img += ascii_str[i:i+img_width] + "\n"

    print(ascii_img)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ascii_art.py <image_path> [width]")
        sys.exit(1)

    image_path = sys.argv[1]
    width = 80
    if len(sys.argv) > 2:
        try:
            width = int(sys.argv[2])
        except ValueError:
            print("Width must be an integer")
            sys.exit(1)

    main(image_path, width)