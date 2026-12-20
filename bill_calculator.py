"""
Tiered tariff bill calculator.

Author : Reem Salman Almazroui (23F24541)
Module : COMP 20074 Software Quality Assurance, Middle East College
Project: Utility Billing Engine, tiered tariff calculation

This implements REQ-01 of the project: a customer's consumption is split
across the tariff bands, and each part is charged at the rate of the band
it falls into. Someone who uses more only pays the higher rate on the
extra units, not on the whole reading.

Tiered tariff bill calculator.

Author : Reem Salman Almazroui (23F24541)
Module : COMP 20074 Software Quality Assurance, Mi
Project: Utility Billing Engine, tiered tariff calculation

This implements REQ-01 of the project: a customer's consumption is split
across the tariff bands, and each part is charged at the rate of the band
it falls into. Someone who uses more only pays the higher rate on the
extra units, not on the whole reading.

A minimum charge applies when the calculated amount is very small, which
is how the utility covers the cost of keeping an account active.
"""

import math

# Tariff structure assumed by this project.
# Each entry is (band size in kWh, rate per kWh in OMR).
# The final band genuinely has no upper limit, so its size is infinity.
TARIFF_BANDS = [
    (2000, 0.014),
    (4000, 0.025),
    (float("inf"), 0.040),
]

# Smallest amount that can appear on a bill, in OM
MINIMUM_CHARGE = 2.000


def calculate_bill(consumption, bands=TARIFF_BANDS, minimum=MINIMUM_CHARGE):
    """
    Work out the bill for one meter reading.

    consumption -- units used in the period, in kWh
    bands       -- list of (size, rate) pairs, low
    minimum     -- minimum charge applied to very small bills

    Returns the amount due in OMR, rounded to 3 de
    Raises ValueError if the reading is not a finite number or is negative.
    """
    # bool is excluded even though Python counts i
    # is not a meter reading. Decimal is excluded as well: the tariff rates
    # here are floats, so mixing the two defeats t
    if isinstance(consumption, bool) or not isinstance(consumption, (int, float)):
        raise ValueError(
            "Reading must be an int or float, received "
            f"{type(consumption).__name__}")

    # Only a float can be nan or inf. An int is always finite, and calling
    # math.isfinite on a very large int raises Ove
    if isinstance(consumption, float) and not math.isfinite(consumption):
        raise ValueError(
            f"Reading must be a finite number, rec

    if consumption < 0:
        raise ValueError(f"Reading cannot be negative, received {consumption!r}")

    total = 0.0
    remaining = consumption

    # Walk the bands from the cheapest upwards and
    # the reading at its own rate.
    for size, rate in bands:
        if remaining > size:
            total = total + (size * rate)
            remaining = remaining - size
        else:
            total = total + (remaining * rate)
            remaining = 0.0

    if total < minimum:
        total = minimum

    return round(total, 3)


if __name__ == "__main__":
    for reading in [0, 500, 2000, 3500, 10000]:
        print(f"{reading:>6} kWh  ->  {calculate_b
