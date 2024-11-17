# Class for formatting text with colors and styles for terminal output
class TextFormatter:

    # Dictionary defining color codes for different text colors
    COLORS = {
        'black': '\x1b[90m',
        'orange': '\x1b[94m',
        'cyan': '\x1b[96m',
        'green': '\x1b[92m',
        'magenta': '\x1b[95m',
        'red': '\x1b[91m',
        'white': '\x1b[97m',
        'yellow': '\x1b[93m'
    }

    # Dictionary defining style codes for different text formatting styles
    STYLES = {
        'bold': '\033[1m',
        'underline': '\033[4m',
        'italic': '\033[3m',
        'strikethrough': '\033[9m'
    }

    # Reset code to return text to default formatting
    RESET = '\x1b[00m'

    # Static method to format text with optional color and styles
    @staticmethod
    def format(text, color=None, styles=None):
        color_code = TextFormatter.COLORS.get(color, '')

        style_codes = ''.join([TextFormatter.STYLES.get(style, '') for style in (styles or [])])

        return f"{color_code}{style_codes}{text}{TextFormatter.RESET}"
