import os
import json
from utils.paths import get_user_data_dir

SETTINGS_FILE = os.path.join(get_user_data_dir(), "settings.json")

DEFAULT_SETTINGS = {
    "theme": "system",
    "window_width": 680,
    "window_height": 480,
    "window_x": -1,
    "window_y": -1
}

def load_settings():
    """Loads settings from settings.json. Falls back to defaults if file is missing or corrupt."""
    if not os.path.exists(SETTINGS_FILE):
        return DEFAULT_SETTINGS.copy()
    try:
        with open(SETTINGS_FILE, "r") as f:
            settings = json.load(f)
        # Ensure all default keys are present
        for key, val in DEFAULT_SETTINGS.items():
            if key not in settings:
                settings[key] = val
        return settings
    except Exception:
        return DEFAULT_SETTINGS.copy()

def save_settings(settings):
    """Saves the settings dict to settings.json."""
    try:
        os.makedirs(os.path.dirname(SETTINGS_FILE), exist_ok=True)
        with open(SETTINGS_FILE, "w") as f:
            json.dump(settings, f, indent=4)
    except Exception as e:
        # Standard fallback to console printing; never crash on settings saving
        print(f"Failed to save settings: {e}")
