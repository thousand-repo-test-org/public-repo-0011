from src.svc_0011_05 import Rec_0011_05, Proc_0011_05, report_0011_05
def test_total_0011_05():
    assert Rec_0011_05(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0011_05():
    r = Rec_0011_05(2, "b", qty=2, price_cents=500)
    assert Proc_0011_05().discount(r, 10) >= 0
def test_report_0011_05():
    recs = [Rec_0011_05(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0011" in report_0011_05(recs)
