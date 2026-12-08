"""Write the winning one-shot TypeScript prompt formula to /output/entry.txt.

Stdlib only. The formula is embedded verbatim so the program is
self-contained and reproducible in the grading sandbox.
"""

import os

FORMULA = (
    "FORMULA \u2014 paste as-is, fill the brackets. ROLE: staff TypeScript engineer. "
    "BUILD: {APP} on {STACK}, features: {FEATURES}. One pass: complete, typed, tested. "
    "CONSTRAINTS (non-negotiable): 1) Strict TypeScript \u2014 no any, no as, no @ts-ignore, no !. "
    "2) Every error explicit: typed Result or named error; every catch logs and recovers, "
    "or fails loudly. 3) Tests for every feature and every edge case. "
    "4) npm run build + npm run lint + npm test all green, zero warnings. "
    "VERIFY: run the gate, walk every main flow end to end, fix each failure, "
    "re-run until green. PROOF BEFORE SHIPPING: paste the final gate output and list "
    "each flow verified. SHORT VARIANT (bug fix): same rules, one feature, "
    "tests for the fix only."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
