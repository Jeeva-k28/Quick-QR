# Premium UI Theme configuration for QuickQR

# ----------------------------------------------------------------------
# Color Palette Tokens (tuples: (LightMode, DarkMode))
# ----------------------------------------------------------------------

# Window / Frame Backgrounds (Obsidian Navy Dashboard theme)
COLOR_BG_MAIN = ("#F1F5F9", "#090D16")       # Slate 100 / Deep Obsidian
COLOR_BG_CARD = ("#FFFFFF", "#131924")       # Pure White / Dark Slate Navy
COLOR_BG_INNER = ("#F8FAFC", "#0D121B")      # Slate 50 / Inner Dark obsidian

# Border / Divider lines
COLOR_BORDER = ("#E2E8F0", "#1F2A38")        # Slate 200 / Slate 800

# High Contrast Brand Accents (Indigo Glow)
COLOR_ACCENT = ("#4F46E5", "#6366F1")        # Indigo 600 / Indigo 500
COLOR_ACCENT_HOVER = ("#4338CA", "#4F46E5")  # Indigo 700 / Indigo 600

# Primary Action Text colors
COLOR_TEXT_ON_ACCENT = ("#FFFFFF", "#FFFFFF")

# Typography Hierarchy
COLOR_TEXT_PRIMARY = ("#0F172A", "#F8FAFC")   # Slate 900 / Slate 50
COLOR_TEXT_SECONDARY = ("#64748B", "#94A3B8") # Slate 500 / Slate 400
COLOR_TEXT_MUTED = ("#94A3B8", "#475569")     # Slate 400 / Slate 600

# Control/Secondary Buttons
COLOR_BTN_SEC_BG = ("#F1F5F9", "#1E293B")
COLOR_BTN_SEC_HOVER = ("#E2E8F0", "#334155")
COLOR_BTN_SEC_TEXT = ("#334155", "#E2E8F0")

# Segmented Buttons (Selected/Unselected Outlines)
COLOR_SEG_UNSELECTED_BG = ("#F8FAFC", "#0D121B")
COLOR_SEG_UNSELECTED_HOVER = ("#F1F5F9", "#1E293B")

# Alert / Semantic colors
COLOR_SUCCESS = ("#10B981", "#34D399")       # Emerald 500 / Emerald 400
COLOR_DANGER = ("#EF4444", "#F87171")        # Red 500 / Red 400
COLOR_DANGER_HOVER = ("#DC2626", "#EF4444")

# ----------------------------------------------------------------------
# Typography Config
# ----------------------------------------------------------------------
FONT_FAMILY = "Segoe UI"

FONT_TITLE = (FONT_FAMILY, 24, "bold")
FONT_SECTION = (FONT_FAMILY, 15, "bold")
FONT_BODY = (FONT_FAMILY, 12, "normal")
FONT_BODY_BOLD = (FONT_FAMILY, 12, "bold")
FONT_SMALL = (FONT_FAMILY, 10, "normal")
FONT_SMALL_BOLD = (FONT_FAMILY, 10, "bold")

# ----------------------------------------------------------------------
# Layout Geometry
# ----------------------------------------------------------------------
RADIUS_LARGE = 16
RADIUS_MEDIUM = 10
RADIUS_SMALL = 6
