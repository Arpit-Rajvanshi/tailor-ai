import logging
import sys

def setup_logger(name: str) -> logging.Logger:
    """Configures and returns a logger with standard formatting."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger

def format_file_size(size_in_bytes: str) -> str:
    """Formats bytes to a human-readable string."""
    if not size_in_bytes:
        return "Unknown size"
    try:
        size = int(size_in_bytes)
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
    except ValueError:
        return size_in_bytes

def get_mime_type_category(mime_type: str) -> str:
    """Maps common Google Drive MIME types to categories."""
    mapping = {
        'application/pdf': 'PDF',
        'application/vnd.google-apps.document': 'Google Doc',
        'application/vnd.google-apps.spreadsheet': 'Google Sheet',
        'application/vnd.google-apps.presentation': 'Google Slide',
        'application/vnd.google-apps.folder': 'Folder',
        'image/jpeg': 'Image',
        'image/png': 'Image',
        'text/plain': 'Text',
        'application/zip': 'Archive'
    }
    return mapping.get(mime_type, 'File')
