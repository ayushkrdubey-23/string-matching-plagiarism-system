# -----------------------------
# BUILD LPS ARRAY
# -----------------------------
def build_lps(pattern: str):
    """
    Longest Prefix Suffix array
    Used to skip comparisons
    """
    lps = [0] * len(pattern)

    length = 0  # previous longest prefix suffix
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


# -----------------------------
# KMP SEARCH FUNCTION
# -----------------------------
def kmp_search(text: str, pattern: str):
    """
    Returns all starting indices where pattern is found in text
    """

    if not pattern or not text:
        return []

    lps = build_lps(pattern)

    i = 0  # index for text
    j = 0  # index for pattern

    matches = []

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == len(pattern):
            matches.append(i - j)  # match found
            j = lps[j - 1]

        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches


# -----------------------------
# TEST FUNCTION
# -----------------------------
if __name__ == "__main__":
    text = "this is a simple plagiarism detection system and plagiarism check"
    pattern = "plagiarism"

    result = kmp_search(text, pattern)

    print("TEXT:", text)
    print("PATTERN:", pattern)
    print("MATCH POSITIONS:", result)