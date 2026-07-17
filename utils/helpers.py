from datetime import datetime

def get_timestamp_filename():
    """Generates a timestamp string suitable for file naming: YYYY-MM-DD_HH-MM-SS."""
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def get_formatted_datetime():
    """Generates a reader-friendly date and time representation: YYYY-MM-DD HH:MM:SS."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def sanitize_text(text):
    """Trims whitespace and standardizes input text."""
    if text is None:
        return ""
    return text.strip()

def truncate_text(text, max_len=45):
    """Truncates multiline or long text for single-line display in history lists."""
    if not text:
        return ""
    # Replace newlines with spaces for clean preview line
    single_line = " ".join(text.splitlines())
    if len(single_line) > max_len:
        return single_line[:max_len-3] + "..."
    return single_line
