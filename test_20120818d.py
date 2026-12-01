import importlib

mod = importlib.import_module("20120818d")


def test_szoveges_listak() -> None:
    # sztringekkel dolgozo fuggvenyek tesztelese
    assert mod.f1() == ["AUTO!", "VILLAMOS!", "METRO!"]
    assert mod.f2() == ["Aladar", "Bela", "Cecil"]
    assert mod.f8() == ["p", "i", "a", "a", "l"]
    assert mod.f13() == "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    assert mod.f14() == ["apple", "banana", "kiwi"]
    assert mod.f15() == "10110100"


def test_szamos_listak() -> None:
    # szamokkal dolgozo fuggvenyek tesztelese
    assert mod.f3() == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    assert mod.f4() == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
    assert mod.f5() == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert mod.f6() == [1, 2, 3, 4, 5, 6, 7]
    assert mod.f10() == [0, 2, 4, 6, 8]
    assert mod.f11() == [0, 4, 16, 36, 64, 100, 144, 196, 256, 324]
    assert mod.f12() == [4, 64, 144, 324]


def test_szohossz_es_parok() -> None:
    # szohosszak es tuple parok tesztelese
    assert mod.f7() == [3, 5, 5, 3, 5, 4, 3, 4, 3]
    assert mod.f9() == [
        ("The", 3),
        ("quick", 5),
        ("brown", 5),
        ("fox", 3),
        ("jumps", 5),
        ("over", 4),
        ("the", 3),
        ("lazy", 4),
        ("dog", 3),
    ]
