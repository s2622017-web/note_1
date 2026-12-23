import pytest

from main import calculate_scientific


@pytest.mark.parametrize(
    ("value", "function", "expected"),
    [
        (100, "log10", 2),
        (4, "x²", 16),
        (3, "x³", 27),
        (9, "²√x", 3),
        (5, "x!", 120),
    ],
)
def test_scientific_functions(value, function, expected):
    assert calculate_scientific(value, function) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("value", "function"),
    [(-1, "log10"), (-1, "²√x"), (-2, "x!"), (2.5, "x!")],
)
def test_scientific_functions_reject_invalid_inputs(value, function):
    assert calculate_scientific(value, function) == "Error"


def test_scientific_function_rejects_unknown_function():
    with pytest.raises(ValueError, match="Unknown scientific function"):
        calculate_scientific(1, "unknown")
