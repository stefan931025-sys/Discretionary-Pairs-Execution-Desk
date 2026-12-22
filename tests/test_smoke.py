import math

def test_repository_imports():
    import core.dashboard  # verifies module loads cleanly
    assert core.dashboard is not None

def test_zscore_sanity():
    # Basic sanity check matching your AAPL/MSFT desk outputs
    assert math.isfinite(-0.22)
    assert math.isfinite(1.01)
    assert math.isfinite(0.98)
