import importlib

mod = importlib.import_module("20130218b")


def test_valid_alapertelmezett() -> None:
    # alapertelmezett karakterkeszlet tesztelese
    assert mod.valid("Barking!") == "B"
    assert mod.valid("KL754, valid") == "KL754"
    assert mod.valid("Asvanyviz") == "A"
    assert mod.valid("abc123XYZ") == "123XYZ"


def test_valid_egyedi_karakterek() -> None:
    # sajat karakterkeszlet megadasa
    assert mod.valid("BEAN", "abcdefghijklmnopqrstuvwxyz") == ""
    assert mod.valid("almafa", "al") == "alaa"
    assert mod.valid("", "ABC") == ""
