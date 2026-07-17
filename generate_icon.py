import os
from PIL import Image, ImageDraw

def make_icon():
    """Generates a professional 256x256 app icon with an Indigo background,
    QR code finder patterns, and a yellow lightning bolt, saving it as a multi-size ICO.
    """
    # 256x256 transparent canvas
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 1. Base Card (Indigo square with rounded corners)
    draw.rounded_rectangle(
        [12, 12, 244, 244],
        radius=46,
        fill=(79, 70, 229, 255) # Indigo 600
    )
    
    # 2. QR Code Finder Patterns (Top-Left, Top-Right, Bottom-Left)
    def draw_finder(x, y):
        # Outer White Box (54x54)
        draw.rounded_rectangle([x, y, x+54, y+54], radius=10, fill=(255, 255, 255, 255))
        # Inner Indigo Hole (34x34)
        draw.rounded_rectangle([x+10, y+10, x+44, y+44], radius=6, fill=(79, 70, 229, 255))
        # Center White Dot (18x18)
        draw.rounded_rectangle([x+18, y+18, x+36, y+36], radius=4, fill=(255, 255, 255, 255))
        
    draw_finder(42, 42)
    draw_finder(160, 42)
    draw_finder(42, 160)
    
    # 3. Dynamic Yellow Lightning Bolt ⚡
    # Coordinates mapping a clean, sharp bolt in the bottom-right sector
    bolt_points = [
        (160, 115),  # Top-Left start
        (205, 115),  # Top-Right fold
        (175, 155),  # Mid indent
        (215, 155),  # Outer right peak
        (145, 225),  # Bottom sharp tip
        (170, 172),  # Inner left indent
        (142, 172)   # Left edge
    ]
    draw.polygon(bolt_points, fill=(250, 204, 21, 255)) # Yellow 400
    
    # Save as multi-resolution ICO for Windows compatibility (16x16 up to 256x256 sizes)
    os.makedirs("assets", exist_ok=True)
    icon_path = os.path.join("assets", "app_icon.ico")
    img.save(
        icon_path,
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    )
    print(f"App icon created successfully at: {icon_path}")

if __name__ == "__main__":
    make_icon()
