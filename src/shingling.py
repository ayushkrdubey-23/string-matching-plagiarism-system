import re
from typing import Set, List


# -----------------------------
# TOKENIZER
# -----------------------------
def tokenize(text: str) -> List[str]:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.split()


# -----------------------------
# CREATE SHINGLES (K-GRAMS)
# -----------------------------
def create_shingles(tokens: List[str], k: int = 3) -> Set[str]:
    """
    Converts tokens into k-shingles (word n-grams)
    """
    shingles = set()

    for i in range(len(tokens) - k + 1):
        shingle = " ".join(tokens[i:i + k])
        shingles.add(shingle)

    return shingles


# -----------------------------
# JACCARD SIMILARITY
# -----------------------------
def jaccard_similarity(set1: Set[str], set2: Set[str]) -> float:
    """
    |A ∩ B| / |A ∪ B|
    """
    if not set1 and not set2:
        return 0.0

    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))

    return intersection / union


# -----------------------------
# PLAGIARISM PERCENTAGE
# -----------------------------
def plagiarism_score(text1: str, text2: str, k: int = 3) -> float:
    tokens1 = tokenize(text1)
    tokens2 = tokenize(text2)

    shingles1 = create_shingles(tokens1, k)
    shingles2 = create_shingles(tokens2, k)

    score = jaccard_similarity(shingles1, shingles2)

    return round(score * 100, 2)


# -----------------------------
# TEST FUNCTION
# -----------------------------
if __name__ == "__main__":

    text1 = "Plagiarism detection is important in universities"
    text2 = "In universities plagiarism detection is very important"

    tokens1 = tokenize(text1)
    tokens2 = tokenize(text2)

    shingles1 = create_shingles(tokens1, 3)
    shingles2 = create_shingles(tokens2, 3)

    score = plagiarism_score(text1, text2)

    print("TEXT 1:", text1)
    print("TEXT 2:", text2)

    print("\nSHINGLES 1:", shingles1)
    print("SHINGLES 2:", shingles2)

    print("\nJACCARD SIMILARITY:", score, "%")
