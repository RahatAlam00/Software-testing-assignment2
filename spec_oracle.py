# spec_oracle.py
import re
from typing import Iterable, List, Tuple

ASCII_RE = re.compile(r"^[A-Za-z]$")

class SpecError(Exception):
    pass

def _validate(chars: Iterable[str]) -> List[str]:
    L = list(chars)
    if len(L) == 0:
        raise SpecError("Input must be non-empty.")
    if len(L) > 20:
        raise SpecError("Input must be ≤ 20 characters.")
    for c in L:
        if not isinstance(c, str) or len(c) != 1 or not ASCII_RE.match(c):
            raise SpecError("Only single ASCII letters A–Z or a–z are allowed.")
    return L

def expected_split(chars: Iterable[str]) -> Tuple[List[str], List[str]]:
    """
    Returns (lower_list, upper_list) sorted alphabetically, with duplicates removed,
    strictly following the assignment spec (ASCII letters only, length 1..20).
    """
    L = _validate(chars)
    lower = sorted(set([c for c in L if 'a' <= c <= 'z']))
    upper = sorted(set([c for c in L if 'A' <= c <= 'Z']))
    return lower, upper
