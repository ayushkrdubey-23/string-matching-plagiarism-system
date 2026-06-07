# -----------------------------
# ROLLING HASH SEARCH
# -----------------------------
def rabin_karp_search(text: str, pattern: str, base=256, mod=10**9+7):
    """
    Returns starting indices where pattern is found in text
    using rolling hash technique
    """

    n = len(text)
    m = len(pattern)

    if m > n or m == 0:
        return []

    pattern_hash = 0
    window_hash = 0
    h = 1

    # precompute base^(m-1)
    for i in range(m - 1):
        h = (h * base) % mod

    # compute initial hash
    for i in range(m):
        pattern_hash = (base * pattern_hash + ord(pattern[i])) % mod
        window_hash = (base * window_hash + ord(text[i])) % mod

    matches = []

    # slide window
    for i in range(n - m + 1):

        # check hash match
        if pattern_hash == window_hash:

            # confirm to avoid collision
            if text[i:i + m] == pattern:
                matches.append(i)

        # compute next window hash
        if i < n - m:
            window_hash = (
                base * (window_hash - ord(text[i]) * h) +
                ord(text[i + m])
            ) % mod

            if window_hash < 0:
                window_hash += mod

    return matches


# -----------------------------
# TEST FUNCTION
# -----------------------------
if __name__ == "__main__":
    text = "plagiarism detection is important in plagiarism systems"
    pattern = "plagiarism"

    result = rabin_karp_search(text, pattern)

    print("TEXT:", text)
    print("PATTERN:", pattern)
    print("MATCH POSITIONS:", result)