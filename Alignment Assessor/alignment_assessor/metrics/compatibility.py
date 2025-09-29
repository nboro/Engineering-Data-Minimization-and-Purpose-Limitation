class CompatibilityRatio:
    def __init__(self, tau: float = 0.7):
        self.tau = tau
    def compute(self, dm_pass: bool, pa_score: float) -> float:
        if not dm_pass: return 0.0
        return pa_score