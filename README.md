# Job ad checker

Reads the text of a job ad and tells you what to check before you apply: is the
salary stated with a number, is there an unpaid test, is any fee asked for, is
travel mentioned without details, and what English level they want.

Command line, Python 3, standard library only. No install, no API key, no internet.

## How to run it

```
python3 job_ad_checker.py ads/ad_good.txt
```

Several ads at once:

```
python3 job_ad_checker.py ads/*.txt
```

Needs Python 3.8 or newer. Nothing to install.

## What it prints

```
Job ad: ads/ad_unpaid_test.txt  (64 words)

  Salary       CHECK    salary is mentioned but no number is given
  Unpaid test  CHECK    unpaid test mentioned: "unpaid test"
  Fee          OK       no fee mentioned
  Travel       OK       no travel mentioned
  English      INFO     language asked for: "intermediate English"

Before you apply, 2 things to check:
  - Salary: salary is mentioned but no number is given
  - Unpaid test: unpaid test mentioned: "unpaid test"
```

## The five checks

| Check | What it looks for |
| --- | --- |
| Salary | a number with a currency, or a salary word with no number |
| Unpaid test | "unpaid test", "test without pay", "بدون مقابل" |
| Fee | registration fee, deposit, "رسوم" - never pay to apply |
| Travel | travel or relocation mentioned, and whether a number is given |
| English | the level the ad asks for: B2, fluent, intermediate, basic |

## Files

- `job_ad_checker.py` - the program
- `ads/` - four sample ads: a clean one, one with an unpaid test, one with a fee, and one in Arabic
- `sample-output.txt` - what the program prints for the four samples

## Limits

It is pattern matching, not understanding. It looks for words and numbers, so it
can miss a badly written ad and it can give a false alarm. Read the ad too.
Keywords are in English and Arabic.

## About

Written by Mohamed Khaled, a second-year student, while learning Python.
My first project is [interview-cards](https://github.com/mohamedkhaled19dev/interview-cards).
