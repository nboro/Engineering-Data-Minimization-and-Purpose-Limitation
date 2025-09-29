
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

@dataclass(frozen=True)
class Evidence:
    source_id: str
    section: Optional[str]
    span: Tuple[int, int]
    text: str

@dataclass(frozen=True)
class DataCategory:
    name: str
    type: str
    evidence: Evidence

@dataclass(frozen=True)
class Purpose:
    name: str
    evidence: Evidence

@dataclass
class ArtifactRecord:
    artifact_id: str
    sections: List[str]
    data_categories: List[DataCategory] = field(default_factory=list)
    purposes: List[Purpose] = field(default_factory=list)
    relations: List[Tuple[str, str]] = field(default_factory=list)
