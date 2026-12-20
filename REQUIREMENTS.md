# Requirements

Reem Salman Almazroui (23F24541)
COMP 20074 Software Quality Assurance, Middle East College

Two requirements, both written with numbers so they can be tested.

## REQ-01 Accurate tiered tariff calculation

Charge each part of the reading at the rate of its own band. Apply the
minimum charge when the amount is too small.

| Measure | Target |
| --- | --- |
| Matches the tariff table | 100% |
| Independent paths covered by tests | All |
| Negative readings rejected | 100% |

A customer moving into a higher band should pay the higher rate only on the
extra units. The target is the tariff table, not the code, so the right
answer can be worked out by hand and compared.

**Status: met.**

## REQ-02 Handling bad readings

Reject every invalid reading with a clear error. Produce no bill from one.
Finish a batch of 1,000 readings in under 60 seconds.

Invalid means: negative, blank, missing, not a number, nan, or infinity.

| Measure | Target |
| --- | --- |
| Invalid readings rejected with a clear error | 100% |
| Bills produced from invalid readings | 0 |
| Batch of 1,000 finishes without crashing | 100% |
| Time for the batch | Under 60 seconds |

If the program stops on one bad reading, the rest of the district does not
get billed. This one is about reliability, not correctness.

**Status: met.** Partly met until an input guard was added. Nine regression
tests cover it, tracked as DEF-01 to DEF-05.

---

Judge the code against these two. If you find something outside them, say so
anyway.
