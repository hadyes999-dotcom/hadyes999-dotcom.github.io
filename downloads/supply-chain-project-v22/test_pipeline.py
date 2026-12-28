"""Automated reconciliation tests for Project 7 (Supply Chain synthetic demo)."""
import pipeline

def test_reconcile():
    out = pipeline.main()
    k = out["kpis"][0]
    assert k["total_orders"] == 5000
    assert k["on_time_orders"] + k["late_orders"] == 5000
    assert sum(r["orders"] for r in out["by_region"]) == 5000
    assert sum(r["orders"] for r in out["by_carrier"]) == 5000
    assert sum(r["late_orders"] for r in out["delay_reasons"]) == k["late_orders"]
    assert sum(r["orders"] for r in out["monthly_otd"]) == 5000
    assert out["meta"]["is_real_client"] is False
    print("PROJECT 7 TESTS PASS")

if __name__ == "__main__":
    test_reconcile()
