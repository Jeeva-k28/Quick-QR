import io
import os
import ctypes
import struct
from PIL import Image

# Import win32 modules safely
try:
    import win32clipboard
    import win32con
    WIN32_AVAILABLE = True
except ImportError:
    WIN32_AVAILABLE = False

def copy_text_to_clipboard(text: str) -> bool:
    """Copies text to the Windows clipboard."""
    if not WIN32_AVAILABLE:
        return False
    try:
        win32clipboard.OpenClipboard()
        try:
            win32clipboard.EmptyClipboard()
            win32clipboard.SetClipboardText(text, win32con.CF_UNICODETEXT)
            return True
        finally:
            win32clipboard.CloseClipboard()
    except Exception as e:
        print(f"Error copying text to clipboard: {e}")
        return False

def copy_image_to_clipboard(image: Image.Image) -> bool:
    """Copies a PIL Image directly to the Windows clipboard as a bitmap (CF_DIB).
    
    This enables direct pasting (Ctrl+V) into applications like MS Paint, Word,
    Teams, Discord, and WhatsApp.
    """
    if not WIN32_AVAILABLE:
        return False
    try:
        # Convert image to BMP in-memory
        output = io.BytesIO()
        image.convert("RGB").save(output, "BMP")
        # Extract the raw DIB data (BMP files have a 14-byte header that we must strip)
        dib_data = output.getvalue()[14:]
        output.close()
        
        win32clipboard.OpenClipboard()
        try:
            win32clipboard.EmptyClipboard()
            win32clipboard.SetClipboardData(win32con.CF_DIB, dib_data)
            return True
        finally:
            win32clipboard.CloseClipboard()
    except Exception as e:
        print(f"Error copying image to clipboard: {e}")
        return False

def copy_file_to_clipboard(file_path: str) -> bool:
    """Copies a physical file to the clipboard using the CF_HDROP format.
    
    This mimics copying a file in Windows Explorer, allowing users to paste
    the file itself as an attachment in Outlook, Gmail, Teams, or File Explorer.
    """
    if not WIN32_AVAILABLE:
        return False
    
    if not os.path.exists(file_path):
        print(f"File does not exist: {file_path}")
        return False
        
    try:
        abs_path = os.path.abspath(file_path)
        # UTF-16LE encoding of path list (double-null terminated)
        path_bytes = abs_path.encode('utf-16le') + b'\x00\x00\x00\x00'
        
        # Pack DROPFILES structure:
        # pFiles (4 bytes): offset of file list. Usually 20.
        # pt.x (4 bytes): cursor position (0)
        # pt.y (4 bytes): cursor position (0)
        # fNC (4 bytes): Non-client area flag (0/False)
        # fWide (4 bytes): Unicode strings flag (1/True)
        dropfiles_header = struct.pack('IIIII', 20, 0, 0, 0, 1)
        data = dropfiles_header + path_bytes
        
        win32clipboard.OpenClipboard()
        try:
            win32clipboard.EmptyClipboard()
            # Allocate global memory
            h_global = ctypes.windll.kernel32.GlobalAlloc(
                win32con.GMEM_DDESHARE | win32con.GMEM_MOVEABLE, len(data)
            )
            lp_global = ctypes.windll.kernel32.GlobalLock(h_global)
            ctypes.memmove(lp_global, data, len(data))
            ctypes.windll.kernel32.GlobalUnlock(h_global)
            
            win32clipboard.SetClipboardData(win32con.CF_HDROP, h_global)
            return True
        finally:
            win32clipboard.CloseClipboard()
    except Exception as e:
        print(f"Error copying file to clipboard: {e}")
        return False

def get_clipboard_text() -> str:
    """Safely retrieves Unicode text from the clipboard. Returns None if not available."""
    if not WIN32_AVAILABLE:
        return None
    try:
        win32clipboard.OpenClipboard()
        try:
            if win32clipboard.IsClipboardFormatAvailable(win32con.CF_UNICODETEXT):
                data = win32clipboard.GetClipboardData(win32con.CF_UNICODETEXT)
                if data:
                    return str(data).strip()
        finally:
            win32clipboard.CloseClipboard()
    except Exception:
        pass
    return None
