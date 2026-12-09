import pytest

from batch_calculator import process_calculation


def test_add_signed_decimal_with_whitespace():
    assert process_calculation(" add ", " -2.75 ", " 8.5 ") == ("OK", 5.75, "")


@pytest.mark.parametrize("op,a,b,expected", [
    (" subtract ", " -1.25 ", " 0.4 ", -1.65),
    ("multiply", "-3", "-2.5", 7.5),
    ("divide", "1", "3", 1/3),
    ("divide", "0", "-4", 0),
])
def test_other_operations(op, a, b, expected):
    assert process_calculation(op, a, b) == ("OK", pytest.approx(expected), "")


@pytest.mark.parametrize("op,a,b,code", [
    ("Divide", "garbage", "0", "UNKNOWN_OPERATION"),
    ("", "1", "2", "UNKNOWN_OPERATION"),
    ("divide", "garbage", "0", "INVALID_NUMBER"),
    ("add", "  ", "2", "INVALID_NUMBER"),
    ("multiply", "2", "oops", "INVALID_NUMBER"),
    ("divide", "8", " -0.0 ", "DIVISION_BY_ZERO"),
])
def test_expected_errors(op, a, b, code):
    assert process_calculation(op, a, b) == ("ERROR", "", code)
