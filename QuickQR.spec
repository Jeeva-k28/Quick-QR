# -*- mode: python ; coding: utf-8 -*-
import os
import sys
import customtkinter

# Automatically find customtkinter path to bundle JSON themes and fonts
ctk_path = os.path.dirname(customtkinter.__file__)

datas = [
    (ctk_path, 'customtkinter/'),
]

# Include assets folder if it exists (for icons)
assets_path = os.path.join(os.getcwd(), 'assets')
if os.path.exists(assets_path):
    datas.append((assets_path, 'assets/'))

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=['win32clipboard', 'win32con'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# Single file executable configuration (onefile mode)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='QuickQR',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False, # Hidden CMD console for windowed desktop execution
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=os.path.join('assets', 'app_icon.ico') if os.path.exists(os.path.join('assets', 'app_icon.ico')) else None,
)
