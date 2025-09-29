import csv
from pathlib import Path
class MatricesWriter:
    def __init__(self, out_dir: Path):
        self.out = out_dir; self.out.mkdir(parents=True, exist_ok=True)
    def write(self, name: str, mat: dict):
        p = self.out / f"{name}.csv"
        with p.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["purpose","category","value"])
            for (pur,cat), val in mat.items(): w.writerow([pur, cat, val])
        return p