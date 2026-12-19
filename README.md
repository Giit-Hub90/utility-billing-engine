# Utility Billing Engine

Reem Salman Almazroui (23F24541)
COMP 20074 Software Quality Assurance, Middle East College

Works out an electricity bill from a meter reading. Coursework project.

## Tariff

| Band | Size | Rate per kWh |
| --- | --- | --- |
| 1 | First 2,000 kWh | 0.014 OMR |
| 2 | Next 4,000 kWh | 0.025 OMR |
| 3 | Everything above | 0.040 OMR |

Minimum charge: 2.000 OMR

## Files

| File | What it is |
| --- | --- |
| `bill_calculator.py` | The program |
| `test_bill_calculator.py` | The tests |
| `benchmark_throughput.py` | Speed check |
| `REQUIREMENTS.md` | What it must do |
| `REVIEW_BRIEF.md` | Notes for reviewers |

## Running it

Python 3. Nothing to install.

```bash
python bill_calculator.py
```

```
     0 kWh  ->     2.000 OMR
   500 kWh  ->     7.000 OMR
  2000 kWh  ->    28.000 OMR
  3500 kWh  ->    65.500 OMR
 10000 kWh  ->   288.000 OMR
```

## Tests

```bash
python test_bill_calculator.py
```

18 tests, all passing. I worked the expected amounts out by hand from the
tariff, so the tests check the program against the tariff and not against
itself.

## Reviewers

Please open an issue for anything you find instead of changing the code. My
coursework asks me to record each problem and show how I fixed it.
