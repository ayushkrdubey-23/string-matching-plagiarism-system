import re
import unicodedata
from typing import Tuple, List


# -----------------------------
# TEXT NORMALIZATION FUNCTION
# -----------------------------
def normalize_text(text: str) -> Tuple[str, List[int]]:
    """
    Converts raw text into cleaned text + index mapping

    Returns:
        cleaned_text: str
        index_map: list (maps cleaned index -> original index)
    """

    cleaned_chars = []
    index_map = []

    for i, ch in enumerate(text):
        # Unicode normalization (important for real-world text)
        ch = unicodedata.normalize("NFKC", ch)

        # Replace whitespace with single space
        if ch.isspace():
            ch = " "

        # Keep only letters, numbers, space
        if re.match(r"[A-Za-z0-9 ]", ch):
            cleaned_chars.append(ch.lower())
            index_map.append(i)

    # Convert list → string
    cleaned_text = "".join(cleaned_chars)

    # Collapse multiple spaces
    cleaned_text = re.sub(r"\s+", " ", cleaned_text).strip()

    return cleaned_text, index_map


# -----------------------------
# TOKENIZATION FUNCTION
# -----------------------------
def tokenize(text: str) -> List[str]:
    """
    Splits cleaned text into tokens (words)
    """
    return text.split()


# -----------------------------
# TEST FUNCTION
# -----------------------------
if __name__ == "__main__":
    sample = "Hello, World! This is PLAGIARISM detection."

    cleaned, idx_map = normalize_text(sample)
    tokens = tokenize(cleaned)

    print("\nRAW TEXT:")
    print(sample)

    print("\nCLEANED TEXT:")
    print(cleaned)

    print("\nTOKENS:")
    print(tokens)

    print("\nINDEX MAP (first 20):")
    print(idx_map[:20])