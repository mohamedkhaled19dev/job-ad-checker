#!/usr/bin/env python3
"""Check a job ad before you apply.

Usage:
    python3 job_ad_checker.py ads/ad_good.txt
    python3 job_ad_checker.py ads/*.txt

It reads the ad and reports five things:
salary stated, unpaid test, any fee, travel details, English level.
Standard library only.
"""

import re
import sys
from pathlib import Path

# --- the patterns -----------------------------------------------------------
# Ads can be in English or Arabic, so every pattern has both.

MONEY = re.compile(
    r"(?:(?:EGP|USD|EUR|GBP|SAR|AED|\$|€|£|جنيه|دولار)\s?[\d][\d,\.]*"
    r"|[\d][\d,\.]*\s?(?:EGP|USD|EUR|GBP|جنيه|دولار|per month|/month|monthly|per hour|/hour))",
    re.IGNORECASE,
)
SALARY_WORD = re.compile(r"\b(salary|compensation|راتب|الراتب)\b", re.IGNORECASE)

UNPAID_TEST = re.compile(
    r"(unpaid\s+(test|task|trial|assignment)|test\s+without\s+pay|no\s+pay\s+for\s+the\s+test"
    r"|free\s+(test|trial)\s+task|بدون\s+مقابل|بدون\s+أجر|بدون\s+اجر|اختبار\s+مجاني|اختبار\s+بدون)",
    re.IGNORECASE,
)

FEE = re.compile(
    r"\b(registration\s+fee|application\s+fee|joining\s+fee|security\s+deposit|pay\s+(a\s+)?fee"
    r"|fee\s+to\s+apply|training\s+fee)\b|رسوم|مقابل\s+مادي",
    re.IGNORECASE,
)

TRAVEL = re.compile(
    r"\b(travel|travelling|traveling|relocation|relocate|site\s+visits?|field\s+visits?)\b|سفر|انتقال|تنقل",
    re.IGNORECASE,
)

NO_TRAVEL = re.compile(
    r"(no\s+travel|without\s+travel|no\s+relocation|لا\s+يوجد\s+سفر|بدون\s+سفر|لا\s+سفر)",
    re.IGNORECASE,
)

LEVEL = re.compile(
    r"\b(native|fluent|excellent\s+english|professional\s+english|advanced\s+english"
    r"|upper[\s-]intermediate|intermediate\s+english|basic\s+english|beginner\s+english"
    r"|C2|C1|B2|B1|A2)\b|إنجليزي|انجليزي|الإنجليزية",
    re.IGNORECASE,
)


def read_ad(path):
    """Return the text of one ad file."""
    return Path(path).read_text(encoding="utf-8")


def sentences(text):
    """Split the ad into sentences and lines, so a number in one line
    does not count for a word in another line."""
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [part.strip() for part in parts if part.strip()]


def find_salary(text):
    """(status, note) about the salary."""
    for line in sentences(text):
        if FEE.search(line):
            continue  # a fee is not a salary
        amount = MONEY.search(line)
        if amount:
            return "OK", 'stated: "%s"' % line.strip("-*\u2022 ")[:90]
    if SALARY_WORD.search(text):
        return "CHECK", "salary is mentioned but no number is given"
    return "MISSING", "no salary in the ad"


def find_unpaid_test(text):
    match = UNPAID_TEST.search(text)
    if match:
        return "CHECK", 'unpaid test mentioned: "%s"' % match.group(0).strip()
    return "OK", "no unpaid test mentioned"


def find_fee(text):
    match = FEE.search(text)
    if match:
        return "BAD", 'a fee is asked for: "%s" - do not pay to apply' % match.group(0).strip()
    return "OK", "no fee mentioned"


def find_travel(text):
    for line in sentences(text):
        if TRAVEL.search(line) and not NO_TRAVEL.search(line):
            if re.search(r"\d|%", line):
                return "OK", 'travel mentioned with a detail: "%s"' % line.strip("-*\u2022 ")[:90]
            return "CHECK", 'travel mentioned with no number ("%s"), ask how often' % line.strip("-*\u2022 ")[:70]
    return "OK", "no travel mentioned"


def find_level(text):
    match = LEVEL.search(text)
    if match:
        return "INFO", 'language asked for: "%s"' % match.group(0).strip()
    return "INFO", "no English level is stated in the ad"


def check(text):
    """Run every rule and return a list of (name, status, note)."""
    return [
        ("Salary", *find_salary(text)),
        ("Unpaid test", *find_unpaid_test(text)),
        ("Fee", *find_fee(text)),
        ("Travel", *find_travel(text)),
        ("English", *find_level(text)),
    ]


def print_report(path, findings):
    words = len(re.findall(r"\w+", path[1]))
    print("Job ad: %s  (%d words)" % (path[0], words))
    print("")
    for name, status, note in findings:
        print("  %-12s %-8s %s" % (name + " ", status, note))

    problems = [f for f in findings if f[1] in ("CHECK", "BAD", "MISSING")]
    print("")
    if not problems:
        print("Nothing to flag. Read it again, then apply.")
    else:
        count = len(problems)
        print("Before you apply, %d %s to check:" % (count, "thing" if count == 1 else "things"))
        for name, status, note in problems:
            print("  - %s: %s" % (name, note))


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0

    for arg in argv[1:]:
        try:
            text = read_ad(arg)
        except OSError as error:
            print("Could not read %s: %s" % (arg, error))
            continue
        print_report((arg, text), check(text))
        print("")

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
