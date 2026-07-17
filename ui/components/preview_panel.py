import os
import customtkinter as ctk
from PIL import Image, ImageDraw
from tkinter.colorchooser import askcolor
from ui import theme
from services.clipboard import copy_image_to_clipboard
from services.share_service import open_in_explorer, share_via_email

class ShareDialog(ctk.CTkToplevel):
    def __init__(self, parent, file_path, **kwargs):
        super().__init__(parent, **kwargs)
        self.file_path = file_path
        self.title("Share QR Code")
        self.geometry("380x200")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        
        # Center coordinates
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 380) // 2
        y = parent_y + (parent_height - 200) // 2
        self.geometry(f"+{x}+{y}")
        
        self.configure(fg_color=theme.COLOR_BG_MAIN)
        self.grid_columnconfigure(0, weight=1)
        
        self.title_label = ctk.CTkLabel(
            self,
            text="Share Options",
            font=theme.FONT_TITLE,
            text_color=theme.COLOR_TEXT_PRIMARY
        )
        self.title_label.pack(pady=(15, 5))
        
        self.info_label = ctk.CTkLabel(
            self,
            text="Select your sharing destination:",
            font=theme.FONT_BODY,
            text_color=theme.COLOR_TEXT_SECONDARY
        )
        self.info_label.pack(pady=(0, 10))
        
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(fill="x", padx=40)
        
        self.copy_file_btn = ctk.CTkButton(
            self.btn_frame,
            text="📋 Copy File to Clipboard",
            font=theme.FONT_BODY_BOLD,
            fg_color=theme.COLOR_BTN_SEC_BG,
            hover_color=theme.COLOR_BTN_SEC_HOVER,
            text_color=theme.COLOR_BTN_SEC_TEXT,
            corner_radius=theme.RADIUS_MEDIUM,
            height=34,
            command=self._copy_file
        )
        self.copy_file_btn.pack(fill="x", pady=4)
        
        self.email_btn = ctk.CTkButton(
            self.btn_frame,
            text="📧 Email QR Code",
            font=theme.FONT_BODY_BOLD,
            fg_color=theme.COLOR_BTN_SEC_BG,
            hover_color=theme.COLOR_BTN_SEC_HOVER,
            text_color=theme.COLOR_BTN_SEC_TEXT,
            corner_radius=theme.RADIUS_MEDIUM,
            height=34,
            command=self._email_file
        )
        self.email_btn.pack(fill="x", pady=4)
        
        self.status_label = ctk.CTkLabel(
            self,
            text="",
            font=theme.FONT_SMALL,
            text_color=theme.COLOR_SUCCESS
        )
        self.status_label.pack(pady=(5, 0))

    def _show_status(self, message):
        self.status_label.configure(text=message)
        self.after(3000, lambda: self.status_label.configure(text=""))

    def _copy_file(self):
        from services.clipboard import copy_file_to_clipboard
        if copy_file_to_clipboard(self.file_path):
            self._show_status("File copied! Ready to paste (Ctrl+V) as attachment.")
        else:
            self._show_status("Failed to copy file to clipboard.")

    def _email_file(self):
        share_via_email(self.file_path)
        self._show_status("Mail drafted! Press Ctrl+V inside client to attach.")


class PreviewPanel(ctk.CTkFrame):
    def __init__(self, parent, on_style_change_callback, show_status_callback, **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)
        self.on_style_change = on_style_change_callback
        self.show_status = show_status_callback
        
        self.current_raw_image = None
        self.current_filepath = None
        
        # Color mapping models
        self.selected_fill_color = "#000000"
        self.selected_back_color = "#FFFFFF"
        
        self.custom_fill_color = "#4F46E5" # Default custom purple
        self.custom_back_color = "#F5F3FF" # Default custom light lavender
        
        self.grid_columnconfigure(0, weight=1)
        
        # 1. QR DISPLAY CANVAS (Premium card frame with high contrast shadow boundary)
        self.qr_card = ctk.CTkFrame(
            self,
            fg_color=theme.COLOR_BG_CARD,
            border_color=theme.COLOR_BORDER,
            border_width=1,
            corner_radius=theme.RADIUS_LARGE
        )
        self.qr_card.grid(row=0, column=0, pady=(0, 16), sticky="n")
        
        self.qr_label = ctk.CTkLabel(
            self.qr_card,
            text="Welcome to QuickQR",
            width=250,
            height=250,
            font=theme.FONT_BODY_BOLD,
            text_color=theme.COLOR_TEXT_PRIMARY
        )
        self.qr_label.pack(padx=14, pady=14)
        
        # ----------------------------------------------------------------------
        # CUSTOMIZER STYLE CARD
        # ----------------------------------------------------------------------
        self.controls_frame = ctk.CTkFrame(
            self,
            fg_color=theme.COLOR_BG_CARD,
            border_color=theme.COLOR_BORDER,
            border_width=1,
            corner_radius=theme.RADIUS_LARGE
        )
        self.controls_frame.grid(row=1, column=0, sticky="ew", pady=(0, 16))
        self.controls_frame.grid_columnconfigure(1, weight=1)
        
        # Section Header
        self.style_title = ctk.CTkLabel(
            self.controls_frame,
            text="Customize QR Code",
            font=theme.FONT_SECTION,
            text_color=theme.COLOR_TEXT_PRIMARY
        )
        self.style_title.grid(row=0, column=0, columnspan=2, padx=16, pady=(14, 8), sticky="w")
        
        # QR Color Row
        self.fg_color_lbl = ctk.CTkLabel(
            self.controls_frame,
            text="QR Color:",
            font=theme.FONT_SMALL_BOLD,
            text_color=theme.COLOR_TEXT_SECONDARY
        )
        self.fg_color_lbl.grid(row=1, column=0, padx=(16, 8), pady=8, sticky="w")
        
        self.fg_segment = ctk.CTkSegmentedButton(
            self.controls_frame,
            values=["Black", "Blue", "Green", "Custom..."],
            font=theme.FONT_SMALL_BOLD,
            fg_color=theme.COLOR_BG_INNER,
            selected_color=theme.COLOR_ACCENT,
            selected_hover_color=theme.COLOR_ACCENT_HOVER,
            unselected_color=theme.COLOR_SEG_UNSELECTED_BG,
            unselected_hover_color=theme.COLOR_SEG_UNSELECTED_HOVER,
            text_color=theme.COLOR_TEXT_PRIMARY,
            corner_radius=theme.RADIUS_MEDIUM,
            border_width=1,
            command=self._on_fg_color_select
        )
        self.fg_segment.grid(row=1, column=1, padx=(8, 16), pady=8, sticky="ew")
        self.fg_segment.set("Black")
        
        # Background Row
        self.bg_color_lbl = ctk.CTkLabel(
            self.controls_frame,
            text="Background:",
            font=theme.FONT_SMALL_BOLD,
            text_color=theme.COLOR_TEXT_SECONDARY
        )
        self.bg_color_lbl.grid(row=2, column=0, padx=(16, 8), pady=(8, 16), sticky="w")
        
        self.bg_segment = ctk.CTkSegmentedButton(
            self.controls_frame,
            values=["White", "Transparent", "Custom..."],
            font=theme.FONT_SMALL_BOLD,
            fg_color=theme.COLOR_BG_INNER,
            selected_color=theme.COLOR_ACCENT,
            selected_hover_color=theme.COLOR_ACCENT_HOVER,
            unselected_color=theme.COLOR_SEG_UNSELECTED_BG,
            unselected_hover_color=theme.COLOR_SEG_UNSELECTED_HOVER,
            text_color=theme.COLOR_TEXT_PRIMARY,
            corner_radius=theme.RADIUS_MEDIUM,
            border_width=1,
            command=self._on_bg_color_select
        )
        self.bg_segment.grid(row=2, column=1, padx=(8, 16), pady=(8, 16), sticky="ew")
        self.bg_segment.set("White")
        
        # ----------------------------------------------------------------------
        # ACTION GRID LAYOUT (Save PNG highlighted as primary, others secondary)
        # ----------------------------------------------------------------------
        self.action_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.action_frame.grid(row=3, column=0, sticky="ew")
        self.action_frame.grid_columnconfigure(0, weight=1)
        self.action_frame.grid_columnconfigure(1, weight=2) # Save PNG gets twice the visual weight
        self.action_frame.grid_columnconfigure(2, weight=1)
        
        btn_height = 38
        
        # Copy Button (Outline styling)
        self.copy_btn = ctk.CTkButton(
            self.action_frame,
            text="📋 Copy",
            font=theme.FONT_BODY_BOLD,
            fg_color=theme.COLOR_BTN_SEC_BG,
            hover_color=theme.COLOR_BTN_SEC_HOVER,
            text_color=theme.COLOR_BTN_SEC_TEXT,
            corner_radius=theme.RADIUS_MEDIUM,
            height=btn_height,
            command=self._copy_image
        )
        self.copy_btn.grid(row=0, column=0, padx=(0, 4), sticky="ew")
        
        # Save PNG Button (Primary brand accent - grabs attention)
        self.download_btn = ctk.CTkButton(
            self.action_frame,
            text="💾 Save PNG File",
            font=theme.FONT_BODY_BOLD,
            fg_color=theme.COLOR_ACCENT,
            hover_color=theme.COLOR_ACCENT_HOVER,
            text_color=theme.COLOR_TEXT_ON_ACCENT,
            corner_radius=theme.RADIUS_MEDIUM,
            height=btn_height,
            command=self._download_image
        )
        self.download_btn.grid(row=0, column=1, padx=2, sticky="ew")
        
        # Share Button (Outline styling)
        self.share_btn = ctk.CTkButton(
            self.action_frame,
            text="🔗 Share",
            font=theme.FONT_BODY_BOLD,
            fg_color=theme.COLOR_BTN_SEC_BG,
            hover_color=theme.COLOR_BTN_SEC_HOVER,
            text_color=theme.COLOR_BTN_SEC_TEXT,
            corner_radius=theme.RADIUS_MEDIUM,
            height=btn_height,
            command=self._share_image
        )
        self.share_btn.grid(row=0, column=2, padx=(4, 0), sticky="ew")
        
        self._set_buttons_enabled(False)

    def _set_buttons_enabled(self, enabled: bool):
        state = "normal" if enabled else "disabled"
        self.copy_btn.configure(state=state)
        self.download_btn.configure(state=state)
        self.share_btn.configure(state=state)

    def _on_fg_color_select(self, value):
        if value == "Black":
            self.selected_fill_color = "#000000"
        elif value == "Blue":
            self.selected_fill_color = "#2563EB"
        elif value == "Green":
            self.selected_fill_color = "#16A34A"
        elif value.startswith("Custom"):
            # If clicked again while already custom, let user re-pick
            self._prompt_fg_color()
        elif value == "Custom...":
            self._prompt_fg_color()
        self.on_style_change()

    def _prompt_fg_color(self):
        color = askcolor(title="Select QR Foreground Color", initialcolor=self.custom_fill_color)[1]
        if color:
            self.custom_fill_color = color
            self.selected_fill_color = color
            self.fg_segment.configure(values=["Black", "Blue", "Green", f"Custom ({color})"])
            self.fg_segment.set(f"Custom ({color})")
        else:
            self._revert_fg_segment()

    def _revert_fg_segment(self):
        if self.selected_fill_color == "#000000":
            self.fg_segment.set("Black")
        elif self.selected_fill_color == "#2563EB":
            self.fg_segment.set("Blue")
        elif self.selected_fill_color == "#16A34A":
            self.fg_segment.set("Green")
        else:
            self.fg_segment.set(f"Custom ({self.selected_fill_color})")

    def _on_bg_color_select(self, value):
        if value == "White":
            self.selected_back_color = "#FFFFFF"
        elif value == "Transparent":
            self.selected_back_color = "transparent"
        elif value.startswith("Custom"):
            self._prompt_bg_color()
        elif value == "Custom...":
            self._prompt_bg_color()
        self.on_style_change()

    def _prompt_bg_color(self):
        initial = self.custom_back_color if self.custom_back_color != "transparent" else "#FFFFFF"
        color = askcolor(title="Select QR Background Color", initialcolor=initial)[1]
        if color:
            self.custom_back_color = color
            self.selected_back_color = color
            self.bg_segment.configure(values=["White", "Transparent", f"Custom ({color})"])
            self.bg_segment.set(f"Custom ({color})")
        else:
            self._revert_bg_segment()

    def _revert_bg_segment(self):
        if self.selected_back_color == "#FFFFFF":
            self.bg_segment.set("White")
        elif self.selected_back_color == "transparent":
            self.bg_segment.set("Transparent")
        else:
            self.bg_segment.set(f"Custom ({self.selected_back_color})")

    def get_style_params(self) -> tuple:
        """Returns (fill_color_hex, back_color_hex_or_transparent)."""
        return self.selected_fill_color, self.selected_back_color

    def update_preview(self, pil_image: Image.Image, file_path: str):
        """Previews the QR code, drawing a checkerboard underneath if transparent."""
        self.current_raw_image = pil_image
        self.current_filepath = file_path
        
        qr_resized = pil_image.resize((250, 250), Image.Resampling.NEAREST)
        
        if self.selected_back_color == "transparent":
            preview_img = Image.new("RGBA", (250, 250), (255, 255, 255, 255))
            draw = ImageDraw.Draw(preview_img)
            box_size = 10
            for r in range(0, 250, box_size):
                for c in range(0, 250, box_size):
                    if (r // box_size + c // box_size) % 2 == 0:
                        draw.rectangle([c, r, c+box_size, r+box_size], fill=(235, 235, 235, 255))
            preview_img.alpha_composite(qr_resized)
        else:
            preview_img = qr_resized
            
        ctk_image = ctk.CTkImage(
            light_image=preview_img,
            dark_image=preview_img,
            size=(250, 250)
        )
        
        self.qr_label.configure(text="", image=ctk_image)
        self.qr_label.image = ctk_image
        self._set_buttons_enabled(True)

    def _copy_image(self):
        """Copies the customized image to the clipboard."""
        if not self.current_raw_image:
            return
            
        img_to_copy = self.current_raw_image
        if self.selected_back_color == "transparent":
            # Flatten onto white for standard clipboard compatibility
            flattened = Image.new("RGB", (1024, 1024), (255, 255, 255))
            flattened.paste(self.current_raw_image, (0, 0), self.current_raw_image)
            img_to_copy = flattened
            
        if copy_image_to_clipboard(img_to_copy):
            self.show_status("QR Code copied to clipboard as image!")
        else:
            self.show_status("Error: Clipboard locked or unavailable.")

    def _download_image(self):
        """Opens file saver dialog to write the customized raw PNG file."""
        if not self.current_raw_image:
            return
            
        file_path = ctk.filedialog.asksaveasfilename(
            parent=self,
            title="Save QR Code",
            initialfile="QRCode.png",
            filetypes=[("PNG Image", "*.png")],
            defaultextension=".png"
        )
        
        if file_path:
            try:
                self.current_raw_image.save(file_path, "PNG")
                self.show_status(f"Saved: {os.path.basename(file_path)}")
            except Exception as e:
                self.show_status(f"Error saving: {str(e)}")

    def _share_image(self):
        """Opens sharing popup."""
        if not self.current_filepath:
            return
        ShareDialog(self.winfo_toplevel(), self.current_filepath)
