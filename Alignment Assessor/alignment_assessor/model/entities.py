from dataclasses import dataclass, field
from typing import Dict, List, Set, Tuple

@dataclass
class ArtifactEvidence:
    artifact_id: str
    purposes: Set[str]
    required_by_purpose: Dict[str, Set[str]]

@dataclass
class CodeEvidence:
    modules: List[str]
    accessed_categories: Set[str]
    by_purpose: Dict[str, Set[str]]

@dataclass
class AlignmentInputs:
    artifact: ArtifactEvidence
    code: CodeEvidence

@dataclass
class AlignmentResult:
    required: Dict[Tuple[str,str], int]
    accessed: Dict[Tuple[str,str], int]