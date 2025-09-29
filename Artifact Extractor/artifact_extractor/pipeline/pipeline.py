
from pathlib import Path
from typing import Tuple
from ..utils.logger import Logger, StdLogger
from ..io.loaders import DirWalker, TxtLoader, DocxLoader
from ..extraction.patterns import PatternBasedExtractor
from ..model.entities import ArtifactRecord

class ArtifactPipeline:
    def __init__(self, logger: Logger | None = None):
        self.logger = logger or StdLogger()
        self.txt = TxtLoader()
        self.docx = DocxLoader()

    def _load(self, p: Path) -> Tuple[str, str]:
        if p.suffix.lower() == '.txt':
            return self.txt.load(p)
        elif p.suffix.lower() == '.docx':
            return self.docx.load(p)
        raise ValueError(f"Unsupported file type: {p}")

    def run(self, in_dir: Path, report_dir: Path, features_dir: Path) -> None:
        walker = DirWalker(in_dir)
        report_dir.mkdir(parents=True, exist_ok=True)
        features_dir.mkdir(parents=True, exist_ok=True)
        n = 0
        for fp in walker.iter_files():
            art_id, text = self._load(fp)
            self.logger.info(f"Processing {fp.name} -> {art_id}")
            extractor = PatternBasedExtractor(artifact_id=art_id)
            datas = extractor.extract_data_categories(text)
            purposes = extractor.extract_purposes(text)
            relations = extractor.link_relations(text, datas, purposes)
            rec = ArtifactRecord(artifact_id=art_id, sections=[], data_categories=datas, purposes=purposes, relations=relations)
            from ..exporters.text_report import TextReportExporter
            from ..exporters.features import FeaturesExporter
            report_path = TextReportExporter(report_dir).export(rec)
            feat_path = FeaturesExporter(features_dir).export(rec)
            self.logger.info(f"Wrote {report_path.name} and {feat_path.name}")
            n += 1
        self.logger.info(f"Completed {n} artifact(s)")
