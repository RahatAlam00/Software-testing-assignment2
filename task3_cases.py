# task3_cases.py
# Seven VALID cases (within spec) + short purposes for your report.

CASES = [
    # 1. Spec example-like mixed with dupes
    (["C", "a", "b", "Z", "c", "Z"], "Mixed input with duplicates; tests sorting + de-dup on both"),

    # 2. All lowercase with duplicates
    (["a", "a", "a", "b", "c"], "Lowercase only, heavy duplicates; tests de-dup + sort"),

    # 3. All uppercase with duplicates
    (["Z", "Z", "Y", "Y", "X"], "Uppercase only with duplicates; tests de-dup + sort"),

    # 4. Balanced mixed small
    (["A", "b", "C", "d", "E"], "Balanced mix; tests splitting both lists and sort"),

    # 5. Single element (lower)
    (["a"], "Minimum valid size; tests trivial lower output"),

    # 6. Length = 20 boundary (valid)
    (list("abcdefghijklmnopqrst"), "Boundary length 20 (all lower); tests size limit and sorting"),

    # 7. Alternating pattern mixed
    (list("aAbBcCdDeE"), "Alternating case; tests correct partitioning and de-dup"),
]
