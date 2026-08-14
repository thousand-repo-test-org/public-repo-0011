from src.svc_0011_15 import Rec_0011_15, Proc_0011_15, report_0011_15
def test_total_0011_15():
    assert Rec_0011_15(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0011_15():
    r = Rec_0011_15(2, "b", qty=2, price_cents=500)
    assert Proc_0011_15().discount(r, 10) >= 0
def test_report_0011_15():
    recs = [Rec_0011_15(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0011" in report_0011_15(recs)
