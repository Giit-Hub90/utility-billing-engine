"""
Basis path tests for calculate_bill().

Author : Reem Salman Almazroui (23F24541)
Module : COMP 20074 Software Quality Assurance, Middle East College
Project: Utility Billing Engine, tiered tariff calculation

One test per independent path of the control flow graph, which is the
coverage basis path testing asks for. V(G) is 5, so there are 5 tests.
Expected values are worked out by hand from the tariff table, not copied
from the program's own output.
"""

from bill_calculator import calculate_bill, TARIFF_BANDS, MINIMUM_CHARGE

passed = 0
failed = []


def check(label, got, want):
    global passed
    if got == want:
        print(f"  PASS  {label}")
        print(f"        expected {want}, got {got}")
        passed += 1
    else:
        print(f"  FAIL  {label}")
        print(f"        expected {want}, got {got}")
        failed.append(label)


print("Path 1 - negative reading is rejected")
try:
    calculate_bill(-1)
    check("TC-01 raises ValueError", "no exception", "ValueError")
except ValueError as e:
    check("TC-01 raises ValueError", "ValueError", "ValueError")
    print(f"        message: {e}")

print("\nPath 2 - no tariff bands configured, minimum charge applies")
# Loop body never runs, so total stays 0 and the minimum takes over.
check("TC-02 empty band list", calculate_bill(100, bands=[]), 2.000)

print("\nPath 3 - reading fits inside the first band")
# 500 * 0.014 = 7.000, which is above the minimum.
check("TC-03 reading 500 kWh", calculate_bill(500), 7.000)

print("\nPath 4 - reading spans more than one band")
# 2000 * 0.014 = 28.000  then  1500 * 0.025 = 37.500  ->  65.500
check("TC-04 reading 3500 kWh", calculate_bill(3500), 65.500)

print("\nPath 5 - calculated amount falls below the minimum charge")
# 50 * 0.014 = 0.700, so the bill is raised to the minimum.
check("TC-05 reading 50 kWh", calculate_bill(50), 2.000)

print("\n--- band boundaries, which is where a tiered calculation usually breaks ---")
# Just under, exactly on, and just over each boundary. The step across a
# boundary should be the next band's rate, not the previous one's.
check("1999 kWh  (just inside band 1)", calculate_bill(1999), 27.986)
check("2000 kWh  (exactly on boundary 1)", calculate_bill(2000), 28.000)
check("2001 kWh  (first unit of band 2)", calculate_bill(2001), 28.025)
check("5999 kWh  (just inside band 2)", calculate_bill(5999), 127.975)
check("6000 kWh  (exactly on boundary 2)", calculate_bill(6000), 128.000)
check("6001 kWh  (first unit of band 3)", calculate_bill(6001), 128.040)

# Crossing a boundary by one unit must cost that one unit at the new rate.
step_1 = round(calculate_bill(2001) - calculate_bill(2000), 3)
step_2 = round(calculate_bill(6001) - calculate_bill(6000), 3)
check("step across boundary 1 is band 2's rate", step_1, 0.025)
check("step across boundary 2 is band 3's rate", step_2, 0.040)

print("\n--- very large readings, where the top band must not run out ---")
# The top band is open ended. An earlier version sized it at 999,999 and the
# loop subtracts whatever a band absorbs, so a reading past that left the
# surplus uncharged and the bill capped. Expected values worked out by hand:
#   2000*0.014 + 4000*0.025 + (reading - 6000)*0.040
check("1006000 kWh charged in full", calculate_bill(1006000), 40128.000)
check("2000000 kWh charged in full", calculate_bill(2000000), 79888.000)

print("\n--- invalid readings must be rejected with a handled ValueError ---")
# Found by internal inspection on 20 December, after the first eighteen tests
# were already passing. Every one of these returned a bill or raised an
# unhandled TypeError before the input guard was added. REQ-02 asks for a
# handled error that names the problem, so a silent nan bill fails it.


def rejects(label, value):
    """A reading is rejected only if the error is a handled ValueError."""
    try:
        got = calculate_bill(value)
        check(label, f"returned {got}", "ValueError")
    except ValueError:
        check(label, "ValueError", "ValueError")
    except Exception as exc:                     # noqa: BLE001
        check(label, type(exc).__name__, "ValueError")


rejects("not a number raises ValueError", float("nan"))
rejects("positive infinity raises ValueError", float("inf"))
rejects("negative infinity raises ValueError", float("-inf"))
rejects("True is not a reading", True)
rejects("Decimal is not accepted", __import__("decimal").Decimal("500"))
rejects("text is not a reading", "abc")
rejects("missing reading raises ValueError", None)

# A bad record in a batch must not poison the total of the good ones.
_batch = [500, float("nan"), 3500]
_total, _rejected = 0.0, 0
for _r in _batch:
    try:
        _total += calculate_bill(_r)
    except ValueError:
        _rejected += 1
check("one bad record does not poison the batch total", _total, 72.5)
check("the bad record is counted as rejected", _rejected, 1)

print("\n--- extra checks on the tariff table itself ---")
check("bands are ordered by rate", [r for _, r in TARIFF_BANDS],
      sorted(r for _, r in TARIFF_BANDS))
check("minimum charge is positive", MINIMUM_CHARGE > 0, True)
check("zero reading still pays the minimum", calculate_bill(0), 2.000)

print(f"\n{'=' * 50}")
print(f"passed: {passed}   failed: {len(failed)}")
if failed:
    print("failing tests:", ", ".join(failed))
print(f"{'=' * 50}")
