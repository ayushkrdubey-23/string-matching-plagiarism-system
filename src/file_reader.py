# src/file_reader.py

import os
from pdfminer.high_level import extract_text as extract_pdf_text
import docx


# -----------------------------
# READ TXT FILE
# -----------------------------
def read_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


# -----------------------------
# READ PDF FILE
# -----------------------------
def read_pdf(file_path: str) -> str:
    text = extract_pdf_text(file_path)
    return text


# -----------------------------
# READ DOCX FILE
# -----------------------------
def read_docx(file_path: str) -> str:
    doc = docx.Document(file_path)
    full_text = []

    for para in doc.paragraphs:
        full_text.append(para.text)

    return "\n".join(full_text)


# -----------------------------
# UNIVERSAL FILE READER
# -----------------------------
def load_document(file_path: str) -> str:
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".txt":
        return read_txt(file_path)

    elif ext == ".pdf":
        return read_pdf(file_path)

    elif ext == ".docx":
        return read_docx(file_path)

    else:
        raise ValueError("Unsupported file format: " + ext)


# -----------------------------
# TEST FUNCTION
# -----------------------------
if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sample_path = os.path.join(BASE_DIR, "documents", "sample.txt")

    text = load_document(sample_path)

    print("\n===== EXTRACTED TEXT =====\n")
    print(text[:1000])  # preview first 1000 chars
    