import os
import time
import threading
import customtkinter as ctk
from ui import theme
from ui.components.input_panel import InputPanel
from ui.components.preview_panel import PreviewPanel
from services.qr_service import generate_qr_image
from utils.settings import load_settings, save_settings
from services.clipboard import get_clipboard_text

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Load user configuration settings
        self.settings = load_settings()
        self._detected_clipboard_url = None
        
        # Apply initial appearance preferences
        ctk.set_appearance_mode(self.settings.get("theme", "system"))
        ctk.set_default_color_theme("blue")
        
        self.title("QuickQR")
        self._apply_geometry_settings()
        
        # Set window size constraints
        self.minsize(660, 460)
        
        # Configure root layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0) # Footer
        
        # Content frame (Margins container)
        self.main_container = ctk.CTkFrame(self, fg_color=theme.COLOR_BG_MAIN, corner_radius=0)
        self.main_container.grid(row=0, column=0, sticky="nsew")
        
        # Side-by-side layout inside container
        self.main_container.grid_columnconfigure(0, weight=1) # Left panel expands
        self.main_container.grid_columnconfigure(2, weight=0) # Right panel fixed
        self.main_container.grid_rowconfigure(0, weight=1)
        
        # ----------------------------------------------------------------------
        # LEFT COLUMN (Title + Multiline Text Input)
        # ----------------------------------------------------------------------
        self.left_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.left_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        self.left_frame.grid_columnconfigure(0, weight=1)
        self.left_frame.grid_rowconfigure(1, weight=1) # Textbox fills
        
        # Header title
        self.header_frame = ctk.CTkFrame(self.left_frame, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        self.header_frame.grid_columnconfigure(0, weight=1)
        
        self.logo_label = ctk.CTkLabel(
            self.header_frame,
            text="⚡ QuickQR",
            font=theme.FONT_TITLE,
            text_color=theme.COLOR_TEXT_PRIMARY,
            anchor="w"
        )
        self.logo_label.grid(row=0, column=0, sticky="w")
        
        self.tagline_label = ctk.CTkLabel(
            self.header_frame,
            text="Real-time Customizer",
            font=theme.FONT_SMALL_BOLD,
            text_color=theme.COLOR_ACCENT,
            anchor="e"
        )
        self.tagline_label.grid(row=0, column=1, sticky="e")
        
        # Text Input component
        self.input_panel = InputPanel(
            self.left_frame,
            on_change_callback=self._on_text_change,
            on_clipboard_click_callback=self._on_clipboard_click
        )
        self.input_panel.grid(row=1, column=0, sticky="nsew")
        
        # Vertical divider separator
        self.divider = ctk.CTkFrame(self.main_container, width=1, fg_color=theme.COLOR_BORDER)
        self.divider.grid(row=0, column=1, sticky="ns", pady=20)
        
        # ----------------------------------------------------------------------
        # RIGHT COLUMN (Preview + Style Selectors + Actions)
        # ----------------------------------------------------------------------
        self.right_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.right_frame.grid(row=0, column=2, sticky="nsew", padx=20, pady=20)
        self.right_frame.grid_columnconfigure(0, weight=1)
        
        # Preview and controls panel
        self.preview_panel = PreviewPanel(
            self.right_frame,
            on_style_change_callback=self._on_style_change,
            show_status_callback=self._update_status_bar
        )
        self.preview_panel.grid(row=0, column=0, sticky="n")
        
        # ----------------------------------------------------------------------
        # FOOTER (Status Log + Theme Toggle)
        # ----------------------------------------------------------------------
        self.footer = ctk.CTkFrame(self, height=32, fg_color=theme.COLOR_BG_CARD, corner_radius=0, border_color=theme.COLOR_BORDER, border_width=1)
        self.footer.grid(row=1, column=0, columnspan=2, sticky="ew")
        
        self.status_label = ctk.CTkLabel(
            self.footer,
            text="Ready",
            font=theme.FONT_SMALL,
            text_color=theme.COLOR_TEXT_SECONDARY
        )
        self.status_label.pack(side="left", padx=15)
        
        self.theme_btn = ctk.CTkButton(
            self.footer,
            text=self._get_theme_toggle_text(),
            font=theme.FONT_SMALL_BOLD,
            fg_color="transparent",
            text_color=theme.COLOR_TEXT_PRIMARY,
            hover_color=theme.COLOR_BORDER,
            width=90,
            height=24,
            corner_radius=theme.RADIUS_SMALL,
            command=self._toggle_theme_flow
        )
        self.theme_btn.pack(side="right", padx=15, pady=4)
        
        # Bind close actions
        self.protocol("WM_DELETE_WINDOW", self._save_settings_and_close)
        
        # Display the initial default QR code
        self._load_initial_qr()
        
        # Start the clipboard checker background loop
        self._check_clipboard()

    def _apply_geometry_settings(self):
        """Loads and applies window dimensions and positions."""
        w = self.settings.get("window_width", 680)
        h = self.settings.get("window_height", 480)
        x = self.settings.get("window_x", -1)
        y = self.settings.get("window_y", -1)
        
        if x >= 0 and y >= 0:
            self.geometry(f"{w}x{h}+{x}+{y}")
        else:
            self.update_idletasks()
            screen_w = self.winfo_screenwidth()
            screen_h = self.winfo_screenheight()
            x = (screen_w - w) // 2
            y = (screen_h - h) // 2
            self.geometry(f"{w}x{h}+{x}+{y}")

    def _get_theme_toggle_text(self) -> str:
        current = ctk.get_appearance_mode().lower()
        return "🌙 Dark Mode" if current == "light" else "☀️ Light Mode"

    def _toggle_theme_flow(self):
        current = ctk.get_appearance_mode().lower()
        target = "dark" if current == "light" else "light"
        
        ctk.set_appearance_mode(target)
        self.theme_btn.configure(text=self._get_theme_toggle_text())
        
        self.settings["theme"] = target
        save_settings(self.settings)
        self._update_status_bar(f"Theme set to {target.capitalize()} Mode")

    def _update_status_bar(self, message: str):
        self.status_label.configure(text=message)

    def _load_initial_qr(self):
        """Displays welcome text on first launch."""
        self._update_qr_preview("Welcome to QuickQR! Real-time generation active.")
        # Revert text input to empty placeholder
        self.input_panel.set_text("")
        self._update_status_bar("Ready to generate customized QR codes.")

    def _update_qr_preview(self, forced_text: str = None):
        """Constructs and renders the QR image in-memory based on current text and styles."""
        start_time = time.perf_counter()
        
        # Determine text input
        text = forced_text if forced_text is not None else self.input_panel.get_text()
        if not text:
            # Revert to welcome default if field is cleared, styled with current customization choices
            text = "Welcome to QuickQR! Real-time generation active."
            
        try:
            # 1. Fetch fill/background color specifications from selectors
            fill_col, back_col = self.preview_panel.get_style_params()
            
            # 2. Draw QR code image buffer (takes 3-5ms)
            img = generate_qr_image(text, fill_col, back_col)
            
            # 3. Create temp file path for OS share/copy functions
            from utils.paths import get_user_data_dir
            temp_path = os.path.join(get_user_data_dir(), "QRCode_Live_Temp.png")
            
            # 4. Update preview window instantly (takes 1-2ms)
            self.preview_panel.update_preview(img, temp_path)
            
            # 5. Save the image to the temp file path in a background thread to prevent UI micro-stutters
            def save_temp_task():
                try:
                    img.save(temp_path, "PNG")
                except Exception:
                    pass
            threading.Thread(target=save_temp_task, daemon=True).start()
            
            # Log generation metrics
            elapsed_ms = int((time.perf_counter() - start_time) * 1000)
            self._update_status_bar(f"QR updated instantly in {elapsed_ms}ms")
            
        except Exception as e:
            self._update_status_bar(f"Error updating QR: {str(e)}")

    def _on_text_change(self, text: str):
        """Triggered in real-time as the user types/pastes text."""
        self._update_qr_preview(text)

    def _on_style_change(self):
        """Triggered when style control segments or custom colors are updated."""
        self._update_qr_preview()

    def _check_clipboard(self):
        """Checks the Windows clipboard for URLs every 1.5s to toggle the paste badge."""
        clip_text = get_clipboard_text()
        
        is_url = False
        if clip_text:
            clip_text_lower = clip_text.lower()
            # Standard URL checks
            if clip_text_lower.startswith(("http://", "https://", "www.")) or (
                "." in clip_text and not " " in clip_text and len(clip_text) > 4
            ):
                is_url = True
                
        current_text = self.input_panel.get_text()
        
        # Display clipboard paste badge if a new URL is detected on the clipboard
        if is_url and clip_text != current_text:
            self._detected_clipboard_url = clip_text
            self.input_panel.set_clipboard_btn_visible(True)
        else:
            self._detected_clipboard_url = None
            self.input_panel.set_clipboard_btn_visible(False)
            
        # Register next callback tick
        self.after(1500, self._check_clipboard)

    def _on_clipboard_click(self):
        """Triggered when the Clipboard URL Badge is clicked: pastes and generates instantly."""
        if self._detected_clipboard_url:
            self.input_panel.set_text(self._detected_clipboard_url)
            self.input_panel.set_clipboard_btn_visible(False)
            self._update_status_bar("Imported URL from Clipboard and generated QR!")

    def _save_settings_and_close(self):
        """Saves current window coordinates and theme states before closing."""
        try:
            self.settings["window_width"] = self.winfo_width()
            self.settings["window_height"] = self.winfo_height()
            self.settings["window_x"] = self.winfo_x()
            self.settings["window_y"] = self.winfo_y()
            self.settings["theme"] = ctk.get_appearance_mode().lower()
            save_settings(self.settings)
        except Exception as e:
            print(f"Error saving settings on exit: {e}")
            
        self.destroy()
