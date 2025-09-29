
from typing import Protocol, Iterable, Tuple
from pathlib import Path

try:
    from docx import Document  # optional
    HAS_DOCX = True
except Exception:
    HAS_DOCX = False

class DocumentLoader(Protocol):
    def load(self, path: Path) -> Tuple[str, str]:
        """Return (artifact_id, text)"""

class TxtLoader:
    def load(self, path: Path) -> Tuple[str, str]:
        return (path.stem, path.read_text(encoding='utf-8', errors='ignore'))

class DocxLoader:
    def load(self, path: Path) -> Tuple[str, str]:
        if not HAS_DOCX:
            raise RuntimeError("python-docx not installed")
        doc = Document(str(path))
        text = '\n'.join(p.text for p in doc.paragraphs)
        return (path.stem, text)

class DirWalker:
    def __init__(self, base: Path):
        self.base = base

    def iter_files(self) -> Iterable[Path]:
        for p in self.base.rglob('*'):
            if p.suffix.lower() in {'.txt', '.docx'} and p.is_file():
                yield p
