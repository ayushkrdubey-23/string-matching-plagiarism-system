from typing import List, Dict


# -----------------------------
# FINAL PLAGIARISM SCORE ENGINE
# -----------------------------
def compute_final_score(
    kmp_matches: List[int],
    rk_matches: List[int],
    jaccard_score: float,
    text_length: int
) -> Dict:
    """
    Combines multiple algorithm outputs into final plagiarism score
    """

    # -------------------------
    # 1. Exact match score (KMP)
    # -------------------------
    exact_score = min(100, len(kmp_matches) * 5)

    # -------------------------
    # 2. Rolling hash score (Rabin-Karp)
    # -------------------------
    rk_score = min(100, len(rk_matches) * 4)

    # -------------------------
    # 3. Near duplicate score (Jaccard)
    # -------------------------
    near_score = jaccard_score

    # -------------------------
    # 4. Weighted combination
    # -------------------------
    final_score = (
        0.4 * exact_score +
        0.3 * rk_score +
        0.3 * near_score
    )

    final_score = round(min(100, final_score), 2)

    # -------------------------
    # 5. Risk classification
    # -------------------------
    if final_score >= 75:
        risk = "HIGH PLAGIARISM ❌"
    elif final_score >= 40:
        risk = "MEDIUM PLAGIARISM ⚠️"
    else:
        risk = "LOW PLAGIARISM ✅"

    return {
        "final_score": final_score,
        "exact_score": exact_score,
        "rk_score": rk_score,
        "jaccard_score": jaccard_score,
        "risk_level": risk,
        "text_length": text_length
    }


# -----------------------------
# TEST FUNCTION
# -----------------------------
if __name__ == "__main__":

    kmp_matches = [10, 45, 80]
    rk_matches = [5, 60]
    jaccard_score = 68.5

    result = compute_final_score(
        kmp_matches,
        rk_matches,
        jaccard_score,
        200
    )

    print("\n=== PLAGIARISM REPORT ===\n")

    for k, v in result.items():
        print(f"{k}: {v}")
