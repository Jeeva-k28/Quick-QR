import os
import customtkinter as ctk
from PIL import Image
from ui import theme
from services.clipboard import copy_text_to_clipboard

class HistoryItemCard(ctk.CTkFrame):
    """A single card in the history list displaying details about a saved QR code."""
    def __init__(self, parent, entry, on_select, on_regenerate, on_delete, **kwargs):
        super().__init__(parent, fg_color=theme.COLOR_BG_CARD, border_color=theme.COLOR_BORDER, border_width=1, corner_radius=theme.RADIUS_MEDIUM, **kwargs)
        self.entry = entry
        self.on_select = on_select
        self.on_regenerate = on_regenerate
        self.on_delete = on_delete
        
        # Grid layout configuration
        self.grid_columnconfigure(1, weight=1)
        
        # 1. Load Thumbnail
        self.thumbnail_img = self._load_thumbnail(entry.get("image_path"))
        self.thumbnail_ctk = ctk.CTkImage(
            light_image=self.thumbnail_img,
            dark_image=self.thumbnail_img,
            size=(40, 40)
        )
        
        self.thumbnail_label = ctk.CTkLabel(self, image=self.thumbnail_ctk, text="")
        self.thumbnail_label.grid(row=0, column=0, rowspan=2, padx=(10, 10), pady=8, sticky="w")
        
        # 2. Text Content (Truncated Preview)
        raw_text = entry.get("text", "")
        clean_text = " ".join(raw_text.splitlines())
        if len(clean_text) > 28:
            clean_text = clean_text[:25] + "..."
            
        self.text_label = ctk.CTkLabel(
            self,
            text=clean_text,
            font=theme.FONT_SMALL_BOLD,
            text_color=theme.COLOR_TEXT_PRIMARY,
            anchor="w"
        )
        self.text_label.grid(row=0, column=1, padx=(0, 5), pady=(8, 0), sticky="ew")
        
        # 3. Timestamp
        timestamp_str = f"{entry.get('date', '')} {entry.get('time', '')}"
        self.time_label = ctk.CTkLabel(
            self,
            text=timestamp_str,
            font=theme.FONT_SMALL,
            text_color=theme.COLOR_TEXT_MUTED,
            anchor="w"
        )
        self.time_label.grid(row=1, column=1, padx=(0, 5), pady=(0, 8), sticky="ew")
        
        # 4. Action Buttons Container
        self.actions_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.actions_frame.grid(row=0, column=2, rowspan=2, padx=(0, 10), pady=8, sticky="e")
        
        # Copy original text button
        self.copy_btn = ctk.CTkButton(
            self.actions_frame,
            text="Copy",
            font=theme.FONT_SMALL_BOLD,
            fg_color=theme.COLOR_BTN_SEC_BG,
            hover_color=theme.COLOR_BTN_SEC_HOVER,
            text_color=theme.COLOR_BTN_SEC_TEXT,
            width=45,
            height=24,
            corner_radius=theme.RADIUS_SMALL,
            command=self._copy_text
        )
        self.copy_btn.pack(side="left", padx=2)
        
        # Delete history item button
        self.delete_btn = ctk.CTkButton(
            self.actions_frame,
            text="Delete",
            font=theme.FONT_SMALL_BOLD,
            fg_color="transparent",
            hover_color=theme.COLOR_BORDER,
            text_color=theme.COLOR_DANGER,
            width=50,
            height=24,
            corner_radius=theme.RADIUS_SMALL,
            command=self._delete_item
        )
        self.delete_btn.pack(side="left", padx=2)
        
        # Event Bindings for the entire card (except buttons) to allow selection and regeneration
        for widget in [self, self.thumbnail_label, self.text_label, self.time_label]:
            widget.bind("<Button-1>", self._on_single_click)
            widget.bind("<Double-Button-1>", self._on_double_click)
            
        # Add hover effects
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)

    def _load_thumbnail(self, path) -> Image.Image:
        """Attempts to load the QR PNG to generate a thumbnail. Falls back to solid white if missing."""
        if path and os.path.exists(path):
            try:
                # Open and resize to small thumbnail
                with Image.open(path) as img:
                    return img.copy().resize((40, 40), Image.Resampling.NEAREST)
            except Exception:
                pass
        # Default placeholder (Solid White image representing a blank QR)
        return Image.new("RGB", (40, 40), "white")

    def _on_enter(self, event):
        self.configure(fg_color=theme.COLOR_BTN_SEC_BG)

    def _on_leave(self, event):
        self.configure(fg_color=theme.COLOR_BG_CARD)

    def _on_single_click(self, event):
        """Single click loads the text into input fields for review."""
        self.on_select(self.entry.get("text", ""))

    def _on_double_click(self, event):
        """Double click immediately loads and regenerates the QR."""
        self.on_regenerate(self.entry.get("text", ""))

    def _copy_text(self):
        """Copies the item's raw content to the clipboard."""
        raw_text = self.entry.get("text", "")
        copy_text_to_clipboard(raw_text)

    def _delete_item(self):
        """Invokes the delete callback for this entry."""
        self.on_delete(self.entry.get("id"))


class HistoryList(ctk.CTkFrame):
    def __init__(self, parent, on_select_callback, on_regenerate_callback, on_clear_callback, on_delete_callback, **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)
        self.on_select = on_select_callback
        self.on_regenerate = on_regenerate_callback
        self.on_clear = on_clear_callback
        self.on_delete = on_delete_callback
        
        self.grid_columnconfigure(0, weight=1)
        
        # Header Container: Title and Clear All button
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(5, 8))
        self.header_frame.grid_columnconfigure(0, weight=1)
        
        self.header_label = ctk.CTkLabel(
            self.header_frame,
            text="Recent History",
            font=theme.FONT_SECTION,
            text_color=theme.COLOR_TEXT_PRIMARY,
            anchor="w"
        )
        self.header_label.grid(row=0, column=0, sticky="w")
        
        self.clear_all_btn = ctk.CTkButton(
            self.header_frame,
            text="Clear All",
            font=theme.FONT_SMALL_BOLD,
            fg_color="transparent",
            text_color=theme.COLOR_DANGER,
            hover_color=theme.COLOR_BORDER,
            width=70,
            height=26,
            corner_radius=theme.RADIUS_SMALL,
            command=self._confirm_clear_all
        )
        self.clear_all_btn.grid(row=0, column=1, sticky="e")
        
        # Scrollable Frame for history list
        self.scroll_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=theme.COLOR_BG_INNER,
            border_color=theme.COLOR_BORDER,
            border_width=1,
            corner_radius=theme.RADIUS_MEDIUM,
            height=300
        )
        self.scroll_frame.grid(row=1, column=0, sticky="nsew")
        self.scroll_frame.grid_columnconfigure(0, weight=1)
        
        # Placeholder for empty history
        self.empty_label = ctk.CTkLabel(
            self.scroll_frame,
            text="No history yet.\nYour generated QRs will be logged here.",
            font=theme.FONT_BODY,
            text_color=theme.COLOR_TEXT_MUTED,
            justify="center",
            pady=80
        )
        self.empty_label.grid(row=0, column=0, sticky="ew")
        
        self.cards = []

    def populate_history(self, history_data: list):
        """Clears existing widgets and populates the scrollable pane with history cards."""
        # Clean current UI card list
        for card in self.cards:
            card.grid_forget()
            card.destroy()
        self.cards.clear()
        
        if not history_data:
            self.empty_label.grid(row=0, column=0, sticky="ew")
            self.clear_all_btn.configure(state="disabled")
            return
            
        self.empty_label.grid_forget()
        self.clear_all_btn.configure(state="normal")
        
        # Populate new cards
        for idx, entry in enumerate(history_data):
            card = HistoryItemCard(
                self.scroll_frame,
                entry=entry,
                on_select=self.on_select,
                on_regenerate=self.on_regenerate,
                on_delete=self.on_delete
            )
            card.grid(row=idx, column=0, sticky="ew", padx=2, pady=4)
            self.cards.append(card)

    def _confirm_clear_all(self):
        """Triggers clear history callback with safety conformation popup."""
        # Simple confirmation dialog
        confirm = ctk.filedialog.askyesno(
            parent=self,
            title="Clear History",
            message="Are you sure you want to clear all history entries and associated files?\nThis action cannot be undone."
        )
        if confirm:
            self.on_clear()
