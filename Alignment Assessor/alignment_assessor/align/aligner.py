from typing import Dict, Tuple
from ..model.entities import AlignmentInputs, AlignmentResult

class Aligner:
    def __init__(self, inputs: AlignmentInputs):
        self.inp = inputs
    def build(self) -> AlignmentResult:
        req, acc = {}, {}
        for pur, cats in self.inp.artifact.required_by_purpose.items():
            for c in cats: req[(pur,c)] = 1
        for pur, cats in self.inp.code.by_purpose.items():
            for c in cats: acc[(pur,c)] = 1
        return AlignmentResult(required=req, accessed=acc)