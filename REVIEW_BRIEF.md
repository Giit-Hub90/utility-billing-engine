# Review Brief

Reem Salman Almazroui (23F24541)
COMP 20074 Software Quality Assurance, Middle East College

## What the code does

`bill_calculator.py` takes a meter reading and works out the bill. Each part
of the reading is charged at the rate of its band. A minimum charge applies
when the amount is small.

| Band | Size | Rate per kWh |
| --- | --- | --- |
| 1 | First 2,000 kWh | 0.014 |
| 2 | Next 4,000 kWh | 0.025 |
| 3 | Everything above | 0.040 |

Minimum charge: 2.000 OMR

## What it should do

Full details in `REQUIREMENTS.md`.

- **REQ-01** The calculation must match the tariff table exactly.
- **REQ-02** Invalid readings must be rejected with a clear error.

REQ-02 is only partly met right now, and I know about it.

## Running it

Python 3, nothing to install.

```bash
python bill_calculator.py          # five sample readings
python test_bill_calculator.py     # 18 checks, all passing
```

## What would help most

1. Is the calculation right at the band boundaries, especially 2,000 and
   6,000 kWh?
2. Is there anything that would break REQ-02 as the number of readings grows?

Anything else you notice is welcome too.

## How to tell me

Please raise each point as a **GitHub issue** instead of fixing it in the
code. My coursework asks me to record each problem, fix it, and show the fix
worked.

A short title, the input that shows the problem, and what you expected is
plenty.

Thank you for your time.
