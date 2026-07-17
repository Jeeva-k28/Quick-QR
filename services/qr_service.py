import qrcode
from PIL import Image, ImageDraw

def hex_to_rgb(hex_str: str) -> tuple:
    """Converts a hex color string (e.g. '#4F46E5') to a 3-tuple (R, G, B)."""
    hex_str = hex_str.lstrip('#')
    if len(hex_str) == 3:
        hex_str = ''.join(c*2 for c in hex_str)
    try:
        return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))
    except Exception:
        # Fallback to black if invalid
        return (0, 0, 0)

def generate_qr_image(text: str, fill_color: str = "#000000", back_color: str = "#FFFFFF") -> Image.Image:
    """Generates a highly-customized QR code with custom colors and transparency support.
    
    Args:
        text: Input string to encode.
        fill_color: Hex color code (e.g., '#0000FF') for the barcode squares.
        back_color: Hex color code for the background, or 'transparent'.
        
    Returns:
        A 1024x1024 PIL Image with transparent background (RGBA) if requested.
    """
    if not text:
        raise ValueError("Text cannot be empty.")
        
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H, # Highest recovery rating (30% backup area)
        box_size=10,
        border=4,
    )
    qr.add_data(text)
    qr.make(fit=True)
    
    matrix = qr.get_matrix()
    matrix_size = len(matrix)
    
    # Render at a large scale before resizing to avoid fuzzy rounding artifacts
    box_scale = 20
    pixel_dimension = matrix_size * box_scale
    
    # 1. Initialize canvas (RGBA)
    if back_color.lower() == "transparent":
        bg_color_tuple = (0, 0, 0, 0) # Transparent Alpha
    else:
        bg_color_tuple = hex_to_rgb(back_color) + (255,) # Solid Alpha
        
    qr_canvas = Image.new("RGBA", (pixel_dimension, pixel_dimension), bg_color_tuple)
    draw_agent = ImageDraw.Draw(qr_canvas)
    
    # 2. Parse foreground color
    fg_color_tuple = hex_to_rgb(fill_color) + (255,)
    
    # 3. Draw modules block-by-block manually
    for r in range(matrix_size):
        for c in range(matrix_size):
            if matrix[r][c]:
                # Draw square coordinates
                x0 = c * box_scale
                y0 = r * box_scale
                x1 = x0 + box_scale
                y1 = y0 + box_scale
                draw_agent.rectangle([x0, y0, x1, y1], fill=fg_color_tuple)
                
    # 4. Resize to exactly 1024x1024. 
    # Nearest neighbor maintains the crisp corners of the custom modules.
    final_output = qr_canvas.resize((1024, 1024), Image.Resampling.NEAREST)
    
    return final_output
