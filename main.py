"""Write the winning one-shot TypeScript prompt formula to /output/entry.txt.

Stdlib only. The formula is assembled from named sections so each part of
the brief (role, constraints, verification loop, proof, short variant) can be
revised independently, and the program enforces the competition gate itself:
the text must be UTF-8, 1-1000 characters, and not only whitespace, or the
program refuses to write it.
"""

import os

ROLE = "ROLE: staff TypeScript engineer."
BUILD = "BUILD: {APP} on {STACK}, features: {FEATURES}. One pass: complete, typed, tested."
CONSTRAINTS = (
    "CONSTRAINTS (non-negotiable): 1) Strict TypeScript \u2014 no any, no as, "
    "no @ts-ignore, no !. 2) Every error explicit: typed Result or named error; "
    "every catch logs and recovers, or fails loudly. "
    "3) Tests for every feature and every edge case. "
    "4) npm run build + npm run lint + npm test all green, zero warnings."
)
VERIFY = (
    "VERIFY: run the gate, walk every main flow end to end, fix each failure, "
    "re-run until green."
)
PROOF = (
    "PROOF BEFORE SHIPPING: paste the final gate output and list each flow verified."
)
VARIANT = (
    "SHORT VARIANT (bug fix): same rules, one feature, tests for the fix only."
)

HEADER = "FORMULA \u2014 paste as-is, fill the brackets."

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def build_formula() -> str:
    """Assemble the paste-ready formula from its sections."""
    return " ".join([HEADER, ROLE, BUILD, CONSTRAINTS, VERIFY, PROOF, VARIANT])


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    text.encode("utf-8")  # raises if not encodable
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            "formula must be %d-%d chars, got %d"
            % (GATE_MIN_CHARS, GATE_MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("formula must not be only whitespace")


def main() -> None:
    formula = build_formula()
    validate(formula)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(formula + "\n")


if __name__ == "__main__":
    main()
