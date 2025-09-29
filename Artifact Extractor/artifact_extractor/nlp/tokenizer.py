
from typing import List

class SimpleSentenceTokenizer:
    def split(self, text: str) -> List[str]:
        out, cur = [], []
        for ch in text:
            cur.append(ch)
            if ch in '.!?\n':
                seg = ''.join(cur).strip()
                if seg:
                    out.append(seg)
                cur = []
        if cur:
            seg = ''.join(cur).strip()
            if seg:
                out.append(seg)
        return out
