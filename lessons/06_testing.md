---
id: 06
title: Testing Without Calling the Real API
objectives: [write offline tests with fake clients, test failure paths]
estimated_min: 20
---
## Concept
Tests that call a real model are slow, cost credits and give different
answers each time. Pass the client into your function (dependency
injection), then give tests a fake client with fixed replies.

With pytest, files are named `test_*.py`, functions `test_*`, and plain
`assert` is enough. Test failure paths too: empty replies, timeouts, bad
input. Keep the few real-API tests behind a marker such as `integration`.

## Example (runnable)
```python
class FakeClient:
    def __init__(self, reply: str) -> None:
        self.reply = reply
        self.prompts = []

    def complete(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return self.reply


def classify(client, text: str) -> str:
    if not text.strip():
        raise ValueError("text is empty")
    label = client.complete(f"Label as positive or negative: {text}").strip().lower()
    return label if label in {"positive", "negative"} else "unknown"


def test_classify_normalizes_reply() -> None:
    assert classify(FakeClient(" Positive\n"), "great") == "positive"


def test_classify_handles_odd_reply() -> None:
    assert classify(FakeClient("maybe"), "hmm") == "unknown"


test_classify_normalizes_reply()
test_classify_handles_odd_reply()
print("2 tests passed")
```

## Exercise
Add a test proving that `classify` raises `ValueError` for blank text and
that the fake client was never called.

## Quiz
Q1: Why use a fake client in unit tests? | A) it is fast, free and repeatable B) it makes the model smarter C) it removes the need for asserts | answer: A
Q2: What is dependency injection here? | A) installing packages B) passing the client into the function C) editing site-packages | answer: B
Q3: Which function name does pytest collect by default? | A) check_reply B) reply_spec C) test_reply | answer: C
Q4: Which paths should tests cover? | A) only success B) success and failure C) only the prompt text | answer: B
Q5: How are real-API tests usually separated? | A) with a marker B) by deleting them C) with a print call | answer: A
