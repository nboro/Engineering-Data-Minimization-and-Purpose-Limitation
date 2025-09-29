
from typing import Protocol
import sys

class Logger(Protocol):
    def info(self, msg: str) -> None: ...
    def warning(self, msg: str) -> None: ...
    def error(self, msg: str) -> None: ...

class StdLogger:
    def info(self, msg: str) -> None:
        print(f"[INFO] {msg}", file=sys.stdout)
    def warning(self, msg: str) -> None:
        print(f"[WARN] {msg}", file=sys.stdout)
    def error(self, msg: str) -> None:
        print(f"[ERROR] {msg}", file=sys.stderr)
