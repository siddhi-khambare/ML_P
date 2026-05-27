import re

def clean_text(text):
    text = text.upper()
    text = re.sub(r'[^A-Z0-9]', '', text)

    if len(text) < 4:
        return ""

    # Common OCR fixes - letter/number confusion
    # Position-based correction for Indian plates: XX 00 XXX 0000
    def fix_plate(t):
        result = list(t)
        for i, c in enumerate(result):
            if i < 2:  # First 2 = state letters
                if c == '0': result[i] = 'O'
                if c == '1': result[i] = 'I'
                if c == '5': result[i] = 'S'
                if c == '8': result[i] = 'B'
            elif i < 4:  # Next 2 = district digits
                if c == 'O': result[i] = '0'
                if c == 'I': result[i] = '1'
                if c == 'Z': result[i] = '2'
                if c == 'S': result[i] = '5'
                if c == 'B': result[i] = '8'
        return "".join(result)

    # Try to match Indian plate pattern
    pattern = r'([A-Z]{2})([0-9A-Z]{2})([A-Z]{1,3})([0-9]{3,4})'
    match = re.search(pattern, text)

    if match:
        full = match.group(0)
        fixed = fix_plate(full)
        return fixed

    return text