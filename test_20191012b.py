import importlib

mod = importlib.import_module("20191012b")


def test_munchhausen_check() -> None:
    # ismert munchhausen-szamok es nem munchhausen-szamok ellenorzese
    assert mod.munchhausen_check(0) is True
    assert mod.munchhausen_check(1) is True
    assert mod.munchhausen_check(3435) is True
    assert mod.munchhausen_check(2) is False
    assert mod.munchhausen_check(100) is False
    assert mod.munchhausen_check(3436) is False


def test_f1() -> None:
    # tizezer alatti munchhausen-szamok listajanak ellenorzese
    assert mod.f1() == [0, 1, 3435]