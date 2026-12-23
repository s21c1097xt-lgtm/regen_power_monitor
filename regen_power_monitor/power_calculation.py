# Copyright (c) 2026 Kentaro Harata
# SPDX-License-Identifier: MIT

"""Functions for calculating battery regenerative power."""


def calculate_regen_power(voltage: float, current: float) -> float:
    """
    Calculate regenerative power in watts.

    Positive current means battery charging.
    Negative current means battery discharging.
    """
    if voltage < 0:
        raise ValueError('Voltage must not be negative')

    return max(0.0, voltage * current)
