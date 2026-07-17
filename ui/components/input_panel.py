import customtkinter as ctk
from ui import theme

class InputPanel(ctk.CTkFrame):
    def __init__(self, parent, on_change_callback, on_clipboard_click_callback, **kwargs):
        # Premium Card Frame styling
        super().__init__(
            parent,
            fg_color=theme.COLOR_BG_CARD,
            border_color=theme.COLOR_BORDER,
            border_width=1,
            corner_radius=theme.RADIUS_LARGE,
            **kwargs
        )
        self.on_change = on_change_callback
        self.on_clipboard_click = on_clipboard_click_callback
        self.showing_placeholder = True
        self.last_text = ""
        self.placeholder_text = "Type or paste your URL, text, WiFi credentials, UPI link, etc. here..."
        
        # Grid weights (100% width grid)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1) # Textarea expands
        
        # Label: Enter URL or Text
        self.title_label = ctk.CTkLabel(
            self,
            text="Enter URL or Text",
            font=theme.FONT_SECTION,
            text_color=theme.COLOR_TEXT_PRIMARY,
            anchor="w"
        )
        self.title_label.grid(row=0, column=0, sticky="ew", padx=16, pady=(16, 8))
        
        # Outer border frame to implement custom focus borders (glow transition)
        self.textbox_border = ctk.CTkFrame(
            self,
            fg_color=theme.COLOR_BORDER,
            corner_radius=theme.RADIUS_MEDIUM
        )
        self.textbox_border.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 12))
        self.textbox_border.grid_columnconfigure(0, weight=1)
        self.textbox_border.grid_rowconfigure(0, weight=1)
        
        # Multiline Textbox
        self.textbox = ctk.CTkTextbox(
            self.textbox_border,
            font=theme.FONT_BODY,
            fg_color=theme.COLOR_BG_INNER,
            text_color=theme.COLOR_TEXT_MUTED,
            corner_radius=theme.RADIUS_MEDIUM - 1,
            border_width=0,
            wrap="word"
        )
        self.textbox.grid(row=0, column=0, sticky="nsew", padx=1, pady=1)
        
        # Initialize placeholder text
        self.textbox.insert("1.0", self.placeholder_text)
        
        # Bindings for placeholder & typing interaction
        self.textbox.bind("<FocusIn>", self._on_focus_in)
        self.textbox.bind("<FocusOut>", self._on_focus_out)
        self.textbox.bind("<KeyRelease>", self._on_key_release)
        
        # Auto Clipboard Button (Generate QR from Clipboard)
        # Styled as an outline brand button for premium graphics design feeling
        self.clipboard_btn = ctk.CTkButton(
            self,
            text="📋 Generate QR from Clipboard",
            font=theme.FONT_BODY_BOLD,
            fg_color="transparent",
            border_width=1,
            border_color=theme.COLOR_ACCENT,
            text_color=theme.COLOR_ACCENT,
            hover_color=theme.COLOR_BTN_SEC_BG,
            corner_radius=theme.RADIUS_MEDIUM,
            height=40,
            command=self.on_clipboard_click
        )
        self.clipboard_btn.grid(row=2, column=0, sticky="ew", padx=16, pady=(0, 16))
        self.clipboard_btn.grid_remove() # Start hidden

    def _on_focus_in(self, event):
        """Clears placeholder text and highlights the border container (indigo glow)."""
        if self.showing_placeholder:
            self.textbox.delete("1.0", "end")
            self.textbox.configure(text_color=theme.COLOR_TEXT_PRIMARY)
            self.showing_placeholder = False
        
        # Activate border highlight
        self.textbox_border.configure(fg_color=theme.COLOR_ACCENT)
            
    def _on_focus_out(self, event):
        """Restores placeholder text if textbox is empty, and deactivates border highlight."""
        content = self.textbox.get("1.0", "end-1c").strip()
        if not content:
            self.textbox.delete("1.0", "end")
            self.textbox.configure(text_color=theme.COLOR_TEXT_MUTED)
            self.textbox.insert("1.0", self.placeholder_text)
            self.showing_placeholder = True
            
        # Restore border to secondary state
        self.textbox_border.configure(fg_color=theme.COLOR_BORDER)

    def _on_key_release(self, event):
        """Triggers real-time live preview update on text modifications."""
        text = self.get_text()
        if text != self.last_text:
            self.last_text = text
            if self.on_change:
                self.on_change(text)

    def get_text(self) -> str:
        """Retrieves user input, ignoring placeholder text."""
        if self.showing_placeholder:
            return ""
        return self.textbox.get("1.0", "end-1c").strip()

    def set_text(self, text: str):
        """Programmatically inserts text into the entry."""
        self.textbox.delete("1.0", "end")
        if not text:
            # Revert to placeholder
            self.textbox.configure(text_color=theme.COLOR_TEXT_MUTED)
            self.textbox.insert("1.0", self.placeholder_text)
            self.showing_placeholder = True
            self.last_text = ""
        else:
            self.textbox.configure(text_color=theme.COLOR_TEXT_PRIMARY)
            self.textbox.insert("1.0", text)
            self.showing_placeholder = False
            self.last_text = text
            
        # Trigger change handler
        if self.on_change:
            self.on_change(text)

    def set_clipboard_btn_visible(self, visible: bool):
        """Controls visibility of the clipboard trigger button."""
        if visible:
            self.clipboard_btn.grid()
        else:
            self.clipboard_btn.grid_remove()
