---
id: 10
title: Evaluating Model Outputs
objectives: [build a small eval set, score it, catch regressions]
estimated_min: 20
---
## Concept
An eval is a fixed set of inputs with expected results, run again after
every change to a prompt or model. Without it you are judging by memory.

Start small with real examples, including hard ones. Use code checks
(exact match, contains, valid JSON) where possible. Report a pass rate and
list the failures, then set a threshold that a change must meet. Model
output can vary between runs, so repeat important evals.

## Example (runnable)
```python
CASES = [
    {"input": "I love it", "expected": "positive"},
    {"input": "Terrible service", "expected": "negative"},
    {"input": "Not good at all", "expected": "negative"},
]


def naive_model(text: str) -> str:
    return "positive" if "love" in text or "good" in text else "negative"


def evaluate(model, cases: list) -> tuple:
    failures = [c for c in cases if model(c["input"]) != c["expected"]]
    return 1 - len(failures) / len(cases), failures


rate, failed = evaluate(naive_model, CASES)
print(f"pass rate: {rate:.0%}")
for case in failed:
    print("failed:", case["input"])
```

## Exercise
Load the cases from a JSONL file, add two hard cases, and make the script
exit with code 1 when the pass rate is below 0.8.

## Quiz
Q1: When should an eval be run? | A) after prompt or model changes B) only once ever C) never after release | answer: A
Q2: What should an eval set include? | A) only easy inputs B) real and hard examples C) API keys | answer: B
Q3: Which is a deterministic check? | A) a personal impression B) asking a friend C) exact string match | answer: C
Q4: Why list failed cases? | A) to see what to fix B) to raise the score C) to skip testing | answer: A
Q5: Why repeat important evals? | A) code never changes B) model output can vary between runs C) files expire daily | answer: B
