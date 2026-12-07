def count_checks(scores, target):
    """Linear search: return (index or -1, checks made)."""
    checks = 0
    return -1, checks


def same_score_pairs(scores):
    """Compare every pair of students once: return (pairs with the same score, checks)."""
    pairs = 0
    checks = 0
    return pairs, checks


def same_score_pairs_fast(scores):
    """Optimal: count how often each score was seen before (dictionary): n checks."""
    seen = {}
    pairs = 0
    for s in scores:
        pairs = pairs + seen.get(s, 0)
        seen[s] = seen.get(s, 0) + 1
    return pairs, len(scores)



class_a = [45, 62, 78, 85, 91, 56, 73, 62]
class_b = class_a + [88, 45, 70, 99, 62, 81, 77, 50]
results = []
for scores in [class_a, class_b]:
    n = len(scores)
    best = count_checks(scores, scores[0])[1]
    missing = count_checks(scores, 100)[1]
    pairs, pair_checks = same_score_pairs(scores)
    fast_pairs, fast_checks = same_score_pairs_fast(scores)
    results.append((missing, pair_checks))
    print(f"{n} students: best search {best} check, missing score {missing} checks")
    print(f"  same-score pairs: {pairs} with {pair_checks} checks (every pair);"
          f" {fast_pairs} with {fast_checks} checks (dictionary)")
print()
print("From 8 to 16 students (x2):")
print("  dictionary version  : n checks -> O(n) time, O(n) extra space (the best way)")
