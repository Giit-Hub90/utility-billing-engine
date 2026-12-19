# Requirements

Reem Salman Almazroui (23F24541)
COMP 20074 Software Quality Assurance, Middle East College

Two requirements. I put numbers in both so they can be tested instead of
argued about.

---

## REQ-01 Accurate tiered tariff calculation

Charge each part of the reading at the rate of its own band. Apply the
minimum charge when the amount is too small.

| Measure | Target |
| --- | --- |
| Matches the tariff table | 100% |
| Independent paths covered by tests | All |
| Negative readings rejected | 100% |

**Why it matters:** a customer who moves into a higher band should pay the
higher rate only on the extra units. Get it wrong and every bill in the cycle
is wrong.

**Why it helps quality:** the target is the tariff table, not the code. So I
can work out the right answer by hand and compare.

**Status: met.** Tested in `test_bill_calculator.py`.

---

## REQ-02 Handling bad readings

Reject every invalid reading with a clear error. Produce no bill from an
invalid reading. Finish a batch of 1,000 readings in under 60 seconds.

Invalid means: negative, blank, missing, or not a number.

| Measure | Target |
| --- | --- |
| Invalid readings rejected with a clear error | 100% |
| Bills produced from invalid readings | 0 |
| Batch of 1,000 finishes without crashing | 100% |
| Time for the batch | Under 60 seconds |

**Why it matters:** readings come from meters that fail and from people typing
them in. If the program stops on one bad reading, the rest of the district
does not get billed.

**Why it helps quality:** this one is about reliability, not correctness. A
calculation can be right on good data and still be useless if one bad reading
stops everything.

**Status: partly met.** Negative readings are rejected correctly. Blank,
missing and non-numeric readings still crash with an unclear error. Tracked as
DEF-01.

---

## For reviewers

Judge the code against these two. If you find something outside them, say so
anyway, because I sort findings by the requirement they affect.
