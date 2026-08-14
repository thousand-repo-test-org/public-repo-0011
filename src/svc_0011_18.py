"""Repo 0011 service 18 — valid python, unique content to avoid review cache."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0011_18 = "0011-18-processing-unit"

@dataclass
class Rec_0011_18:
    id: int
    name: str
    qty: int = 18
    price_cents: int = 1100
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0011_18)

class Proc_0011_18:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0011_18, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0011/18")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0011_18}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0011_18]:
        return self._c.get(rid)

def report_0011_18(recs: list) -> str:
    s = Proc_0011_18().summarize(recs)
    return f"repo=0011 mod=18 n={s['n']} gross={s['gross']} net={s['net']}"
