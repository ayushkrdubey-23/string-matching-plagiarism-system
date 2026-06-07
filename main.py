# main.py

import os
from datetime import datetime

from src.file_reader import load_document
from src.preprocess import normalize_text
from src.kmp import kmp_search
from src.rabin_karp import rabin_karp_search
from src.shingling import plagiarism_score
from src.scoring import compute_final_score


# -----------------------------
# CREATE OUTPUT DIRECTORIES
# -----------------------------
os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)


# -----------------------------
# SAVE OUTPUT HELPER
# -----------------------------
def save_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


# -----------------------------
# KMP MATCH EXTRACTION
# -----------------------------
def extract_kmp(text1, text2, window=10):
    matches = []
    for i in range(len(text2) - window + 1):
        pattern = text2[i:i + window]
        res = kmp_search(text1, pattern)
        if res:
            matches.extend(res)
    return matches


# -----------------------------
# RABIN-KARP MATCH EXTRACTION
# -----------------------------
def extract_rk(text1, text2, window=10):
    matches = []
    for i in range(len(text2) - window + 1):
        pattern = text2[i:i + window]
        res = rabin_karp_search(text1, pattern)
        if res:
            matches.extend(res)
    return matches


# -----------------------------
# MAIN ENGINE
# -----------------------------
def run(file1, file2):

    print("\n==============================")
    print("🚀 PLAGIARISM DETECTOR STARTED")
    print("==============================\n")

    # LOAD FILES
    text1 = load_document(file1)
    text2 = load_document(file2)

    print("📄 Files Loaded")

    # PREPROCESS
    norm1, _ = normalize_text(text1)
    norm2, _ = normalize_text(text2)

    print("🧹 Text Normalized")

    # SAVE CLEANED TEXT
    save_file("outputs/cleaned_1.txt", norm1)
    save_file("outputs/cleaned_2.txt", norm2)

    # KMP
    print("🔍 Running KMP...")
    kmp_matches = extract_kmp(norm1, norm2)
    save_file("outputs/kmp_matches.txt", str(kmp_matches))

    # RABIN-KARP
    print("🔍 Running Rabin-Karp...")
    rk_matches = extract_rk(norm1, norm2)
    save_file("outputs/rk_matches.txt", str(rk_matches))

    # SHINGLING
    print("📊 Computing Jaccard Similarity...")
    jaccard = plagiarism_score(norm1, norm2)

    save_file("outputs/jaccard.txt", str(jaccard))

    # FINAL SCORE
    print("⚖️ Calculating Final Score...")

    result = compute_final_score(
        kmp_matches,
        rk_matches,
        jaccard,
        len(norm1)
    )

    # -----------------------------
    # CONSOLE OUTPUT (FINAL REPORT)
    # -----------------------------
    print("\n==============================")
    print("📢 FINAL PLAGIARISM REPORT")
    print("==============================")

    for k, v in result.items():
        print(f"{k}: {v}")

    print("\n==============================\n")

    # -----------------------------
    # SAVE FINAL REPORT
    # -----------------------------
    report_text = f"""
PLAGIARISM DETECTOR REPORT
Generated: {datetime.now()}

----------------------------------
Final Score: {result['final_score']}%
Risk Level: {result['risk_level']}
----------------------------------

Exact Score (KMP): {result['exact_score']}
Rabin-Karp Score: {result['rk_score']}
Jaccard Score: {result['jaccard_score']}

Text Length: {result['text_length']}
"""

    save_file("reports/final_report.txt", report_text)

    # JSON-style backup
    save_file("outputs/final_result.txt", str(result))


# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    run("documents/sample.txt", "documents/sample2.txt")
    