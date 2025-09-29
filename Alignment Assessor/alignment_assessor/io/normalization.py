
from typing import Dict, List
def normalize_term(term: str, aliases: Dict[str, List[str]]) -> str:
    t = (term or "").strip().lower()
    if not t: return t
    for canon, alist in aliases.items():
        for a in alist:
            if t == a.lower():
                return canon
    return t
