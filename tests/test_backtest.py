from src.pndt.backtest import BacktestEngine


def test_backtest_is_deterministic_for_seed():
    a = BacktestEngine(seed=42).run(steps=300)
    b = BacktestEngine(seed=42).run(steps=300)
    assert a.pnl_bps == b.pnl_bps
    assert a.fill_rate == b.fill_rate
    assert a.stale_rate == b.stale_rate


def test_metrics_in_valid_ranges():
    s = BacktestEngine(seed=1).run(steps=200)
    assert -1e9 < s.pnl_bps < 1e9
    assert 0 <= s.fill_rate <= 1
    assert 0 <= s.stale_rate <= 1
    assert 0 <= s.cancel_failure_rate <= 1
