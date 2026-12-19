"""
Timed run for REQ-02: 1,000 meter readings in under 60 seconds.

Author : Reem Salman Almazroui (23F24541)
Module : COMP 20074 Software Quality Assurance, Middle East College
Project: Utility Billing Engine, tiered tariff calculation

The readings are spread across all three tariff bands so the batch is not
all cheap single-band work, which would make the result look better than
a real billing run.
"""

import random
import time

from bill_calculator import calculate_bill

BATCH_SIZE = 1000
TARGET_SECONDS = 60

random.seed(20074)  # fixed seed so the run is repeatable

# A spread that looks like a real district: mostly small households, some
# larger ones, a few very heavy users.
readings = (
    [random.randint(0, 2000) for _ in range(600)]
    + [random.randint(2001, 6000) for _ in range(320)]
    + [random.randint(6001, 25000) for _ in range(80)]
)
random.shuffle(readings)

assert len(readings) == BATCH_SIZE, f"expected {BATCH_SIZE} readings"

start = time.perf_counter()
results = [calculate_bill(r) for r in readings]
elapsed = time.perf_counter() - start

print(f"readings processed : {len(results)}")
print(f"elapsed            : {elapsed:.4f} s")
print(f"target             : under {TARGET_SECONDS} s")
print(f"REQ-02 met         : {elapsed < TARGET_SECONDS}")
print(f"average per reading: {elapsed / len(results) * 1000:.4f} ms")
print(f"total billed       : {sum(results):,.3f} OMR")
print(f"smallest bill      : {min(results):.3f} OMR")
print(f"largest bill       : {max(results):.3f} OMR")

# Every reading must produce a bill at or above the minimum charge.
from bill_calculator import MINIMUM_CHARGE

below = [r for r in results if r < MINIMUM_CHARGE]
print(f"bills below minimum: {len(below)}  (must be 0)")
