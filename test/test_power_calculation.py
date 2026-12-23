import pytest

from regen_power_monitor.power_calculation import calculate_regen_power


def test_regenerative_power():
    assert calculate_regen_power(12.0, 2.0) == 24.0


def test_discharging_power_is_zero():
    assert calculate_regen_power(12.0, -2.0) == 0.0


def test_zero_current():
    assert calculate_regen_power(12.0, 0.0) == 0.0


def test_zero_voltage():
    assert calculate_regen_power(0.0, 2.0) == 0.0


def test_negative_voltage_is_rejected():
    with pytest.raises(ValueError):
        calculate_regen_power(-12.0, 2.0)
