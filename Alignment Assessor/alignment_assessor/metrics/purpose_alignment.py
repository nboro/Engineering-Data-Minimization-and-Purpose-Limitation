from rapidfuzz import fuzz

class PurposeAlignmentScore:
    def __init__(self, backend: str = "rapidfuzz", model_name: str | None = None):
        self.backend = backend; self.model = model_name; self._embedder=None

    def _sim(self, a: str, b: str) -> float:
        if self.backend == "sentence-transformers":
            if self._embedder is None:
                from sentence_transformers import SentenceTransformer, util
                self._embedder = (SentenceTransformer(self.model or "sentence-transformers/all-MiniLM-L6-v2"), util)
            model, util = self._embedder
            va = model.encode([a], convert_to_tensor=True, normalize_embeddings=True)
            vb = model.encode([b], convert_to_tensor=True, normalize_embeddings=True)
            import numpy as np
            return float(util.cos_sim(va, vb).cpu().numpy()[0][0])
        return fuzz.token_set_ratio(a, b) / 100.0

    def score(self, declared: list[str], inferred: list[str]) -> float:
        if not declared or not inferred: return 0.0
        sims = []
        for d in declared:
            best = max((self._sim(d, i) for i in inferred), default=0.0)
            sims.append(best)
        return sum(sims)/len(sims)