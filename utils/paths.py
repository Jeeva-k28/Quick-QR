import os
import sys

def get_app_dir():
    """Returns the base directory of the running script or PyInstaller executable."""
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return sys._MEIPASS
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_user_data_dir():
    """Returns the persistent folder in the user's Documents directory for QuickQR settings."""
    user_docs = os.path.join(os.path.expanduser("~"), "Documents")
    app_docs = os.path.join(user_docs, "QuickQR")
    os.makedirs(app_docs, exist_ok=True)
    return app_docs

def get_asset_path(filename):
    """Resolves the path to an asset file in the assets/ directory."""
    return os.path.join(get_app_dir(), "assets", filename)
