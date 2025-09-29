
import re
from typing import List, Tuple
from ..model.entities import Evidence, DataCategory, Purpose

class PatternBasedExtractor:
    def __init__(self, artifact_id: str):
        self.artifact_id = artifact_id
        self.data_lexicon = {
            'name': 'personal',
            'email': 'personal',
            'phone': 'personal',
            'address': 'personal',
            'date of birth': 'sensitive',
            'health': 'sensitive',
            'biometric': 'sensitive',
            'ip address': 'pseudonymous',
            'cookie id': 'pseudonymous',
            'device id': 'pseudonymous',
        }
        self.purpose_lexicon = [
            'customer support', 'billing', 'fraud detection', 'analytics',
            'personalization', 'marketing', 'legal compliance', 'security',
            'service provision', 'research'
        ]

    def _find_spans(self, text: str, term: str) -> List[Tuple[int, int]]:
        spans = []
        for m in re.finditer(re.escape(term), text, flags=re.IGNORECASE):
            spans.append((m.start(), m.end()))
        return spans

    def extract_data_categories(self, text: str) -> List[DataCategory]:
        out: List[DataCategory] = []
        for term, typ in self.data_lexicon.items():
            for s, e in self._find_spans(text, term):
                ev = Evidence(source_id=self.artifact_id, section=None, span=(s, e), text=text[s:e])
                out.append(DataCategory(name=term.lower(), type=typ, evidence=ev))
        return out

    def extract_purposes(self, text: str) -> List[Purpose]:
        out: List[Purpose] = []
        for term in self.purpose_lexicon:
            for s, e in self._find_spans(text, term):
                ev = Evidence(source_id=self.artifact_id, section=None, span=(s, e), text=text[s:e])
                out.append(Purpose(name=term.lower(), evidence=ev))
        for m in re.finditer(r'for\s+([a-z ]{3,40})', text, flags=re.IGNORECASE):
            phrase = m.group(1).strip().strip('.')
            if len(phrase.split()) <= 5:
                s, e = m.span(1)
                ev = Evidence(source_id=self.artifact_id, section=None, span=(s, e), text=phrase)
                out.append(Purpose(name=phrase.lower(), evidence=ev))
        seen = set()
        uniq = []
        for p in out:
            if p.name not in seen:
                uniq.append(p); seen.add(p.name)
        return uniq

    def link_relations(self, text: str, datas: List[DataCategory], purposes: List[Purpose]):
        relations = []
        for d in datas:
            for p in purposes:
                if abs(d.evidence.span[0] - p.evidence.span[0]) < 200:
                    relations.append((d.name, p.name))
        return list(dict.fromkeys(relations))
