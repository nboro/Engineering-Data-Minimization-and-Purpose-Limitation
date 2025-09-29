from dataclasses import dataclass
from typing import Dict, Set

@dataclass
class DMWeights:
    w_accessed_required: float = 1.0
    w_accessed_not_declared: float = -1.0
    w_declared_not_accessed: float = -0.5

class DataMinimizationIndicator:
    def __init__(self, weights: DMWeights):
        self.w = weights

    def per_purpose(self, required: Set[str], accessed: Set[str]) -> float:
        ar = len(required & accessed)
        an = len(accessed - required)
        dn = len(required - accessed)
        score = (self.w.w_accessed_required * ar +
                 self.w.w_accessed_not_declared * an +
                 self.w.w_declared_not_accessed * dn)
        denom = self.w.w_accessed_required * max(1, len(required))
        val = score / denom
        return max(0.0, min(1.0, val))

    def global_score(self, req_by_purpose: Dict[str, Set[str]], acc_by_purpose: Dict[str, Set[str]]) -> float:
        if not req_by_purpose: return 0.0
        vals = []
        for p, r in req_by_purpose.items():
            a = acc_by_purpose.get(p, set())
            vals.append(self.per_purpose(r, a))
        return sum(vals)/len(vals) if vals else 0.0