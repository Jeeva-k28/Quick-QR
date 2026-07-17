# ⚡ QuickQR

**QuickQR** is a simple, modern, lightweight, and offline-first Windows desktop application designed to customize and generate high-resolution, scanner-compatible QR codes instantly.

Built with Python and CustomTkinter, it features a glassmorphic dashboard UI, real-time live preview, custom colors, alpha transparency rendering, and automated clipboard hooks.

---

## 📸 Screenshots

Add your application screenshots to the `screenshots/` folder to showcase them on your GitHub profile:

| Light Mode Dashboard | Dark Mode Dashboard |
| --- | --- |
| ![Light Mode Dashboard](screenshots/light_mode.png) | ![Dark Mode Dashboard](screenshots/dark_mode.png) |

> [!TIP]
> **How to add screenshots**: Create a folder named `screenshots` in this repository, save your screenshots as `light_mode.png` and `dark_mode.png` inside it, and commit them. They will automatically render in the table above!

---

## Key Features

- 🏎️ **Sub-Second Performance**: Launches in under 2 seconds. Updates and redraws QR codes in real-time as you type (**under 5 milliseconds**).
- 📶 **100% Offline**: No network access or cloud services required. Completely private.
- 🎨 **Visual Customization**:
  - **Foreground QR Colors**: Black, Blue, Green, or any Custom color (via native color dialog).
  - **Background Colors**: White, Transparent (draws Photoshop checkered grid in UI), or Custom color.
  - **Scanning Security**: Generates `1024x1024` raw bitmaps with high-redundancy Error Correction Level H.
- 📋 **Automated Clipboard URL Button**: Detects links on your Windows Clipboard. If a new URL is copied, a brand badge `Generate QR from Clipboard` slides into view for one-click generation.
- 💾 **Advanced Copy/Save Actions**:
  - **Copy Image**: Copies raw pixels (`CF_DIB`) for direct paste (Ctrl+V) into Paint, Word, Discord, Teams, or WhatsApp.
  - **Save PNG**: Saves high-resolution PNG (retains full transparency if transparent mode is active).
  - **Share**: Opens local Windows share dialog or default mail attachments draft.

---

## Directory Structure

```text
d:/projects/qr generator/
│
├── assets/
│   └── app_icon.ico       # Application icon (multi-size: 16px to 256px)
│
├── services/
│   ├── qr_service.py      # QR code matrix calculator and custom RGB/RGBA drawer
│   ├── clipboard.py       # Win32 clipboard text checker and image/file injectors
│   └── share_service.py   # Explorer reveals and mail drafts
│
├── ui/
│   ├── main_window.py     # Main layout grid, clipboard poll, and trigger pipes
│   ├── theme.py           # Dashboard color scheme and font tokens
│   └── components/
│       ├── input_panel.py # Textarea input and clipboard URL action button
│       └── preview_panel.py # Checkboard canvas preview and customization controls
│
├── utils/
│   ├── paths.py           # Resolves directories (dev/bundled paths)
│   └── settings.py        # Settings storage (theme, coordinates, size)
│
├── main.py                # Main application entry point
├── QuickQR.exe            # Standalone single-file executable (Windows)
├── requirements.txt       # Production dependencies
├── QuickQR.spec           # PyInstaller spec script
└── README.md              # Documentation (this file)
```

---

## Requirements

- **Operating System**: Windows 10 or Windows 11 (64-bit)
- **Python**: Version 3.8 to 3.12 (with pip package manager installed)

---

## Installation & Running from Source

### Step 1: Install Python
If Python is not installed on your system:
1. Download the installer from the official website: [python.org](https://www.python.org/downloads/windows/).
2. Run the installer and check the box **"Add Python.exe to PATH"**.

### Step 2: Install Dependencies
Open PowerShell or Command Prompt in the project folder and run:
```powershell
pip install -r requirements.txt
```

### Step 3: Run the Application
Start the desktop app by executing:
```powershell
python main.py
```

---

## Building a Standalone Windows Executable (.EXE)

We use **PyInstaller** to bundle the application, Python interpreter, and all assets into a single file that can run on any Windows PC without Python installed.

```powershell
# 1. Install PyInstaller
pip install pyinstaller

# 2. Build single file executable using the spec file
python -m PyInstaller QuickQR.spec --noconfirm
```

Once completed, the standalone executable will be generated at `dist/QuickQR.exe`.
