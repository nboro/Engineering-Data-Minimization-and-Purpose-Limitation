from pathlib import Path
import json, yaml
from ..utils.logger import StdLogger
from ..io.loaders import InputsLoader
from ..align.aligner import Aligner
from ..metrics.dm_indicator import DataMinimizationIndicator, DMWeights
from ..metrics.purpose_alignment import PurposeAlignmentScore
from ..metrics.compatibility import CompatibilityRatio
from ..export.matrices import MatricesWriter
from ..export.report import MarkdownReport

class AlignmentPipeline:
    def __init__(self, tau_dm: float, tau_compat: float, weights: dict, ontology: dict):
        self.logger = StdLogger()
        self.tau_dm = tau_dm; self.tau_compat = tau_compat
        self.dm = DataMinimizationIndicator(DMWeights(
            w_accessed_required = weights.get("w_accessed_required",1.0),
            w_accessed_not_declared = weights.get("w_accessed_not_declared",-1.0),
            w_declared_not_accessed = weights.get("w_declared_not_accessed",-0.5),
        ))
        self.pa = PurposeAlignmentScore(weights.get("similarity_backend","rapidfuzz"),
                                        weights.get("similarity_model"))
        self.compat = CompatibilityRatio(self.tau_compat)
        self.loader = InputsLoader(ontology)

    def run(self, artifacts_features_dir: Path, code_jsonl: Path, out_dir: Path):
        out_dir.mkdir(parents=True, exist_ok=True)
        mats_dir = out_dir / "matrices"; mats = MatricesWriter(mats_dir)
        inputs = self.loader.compose(artifacts_features_dir, code_jsonl)
        align = Aligner(inputs).build()
        mats.write("required", align.required)
        mats.write("accessed", align.accessed)
        # aggregate per purpose from accessed
        acc_by_purpose = {}
        for (p,c), v in align.accessed.items():
            if v: acc_by_purpose.setdefault(p,set()).add(c)
        per_dm = {}
        for p, req in inputs.artifact.required_by_purpose.items():
            acc = acc_by_purpose.get(p,set())
            per_dm[p] = self.dm.per_purpose(req, acc)
        global_dm = self.dm.global_score(inputs.artifact.required_by_purpose, acc_by_purpose)
        declared = sorted(inputs.artifact.purposes)
        inferred = sorted(inputs.code.by_purpose.keys())
        pa_score = self.pa.score(declared, inferred)
        compat = self.compat.compute(global_dm >= self.tau_dm, pa_score)
        summary = {
            "thresholds": {"tau_dm": self.tau_dm, "tau_compat": self.tau_compat},
            "global": {"dm": global_dm, "purpose_alignment": pa_score, "compatibility": compat},
            "per_purpose_dm": per_dm
        }
        (out_dir/"metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        MarkdownReport(out_dir).write(summary)
        return summary