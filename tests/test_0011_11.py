from src.svc_0011_11 import Rec_0011_11, Proc_0011_11, report_0011_11
def test_total_0011_11():
    assert Rec_0011_11(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0011_11():
    r = Rec_0011_11(2, "b", qty=2, price_cents=500)
    assert Proc_0011_11().discount(r, 10) >= 0
def test_report_0011_11():
    recs = [Rec_0011_11(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0011" in report_0011_11(recs)
