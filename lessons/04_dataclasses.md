---
id: 04
title: Dataclasses for Typed Data
objectives: [model messages and settings with dataclasses, avoid shared mutable defaults]
estimated_min: 15
---
## Concept
A dataclass turns a class with annotated fields into a small typed record.
Python writes `__init__`, `__repr__` and `__eq__` for you. LLM code passes
many structured values around (messages, settings, results), and a named
type is safer than a loose dictionary.

Type hints are not checked at runtime, so validate in `__post_init__` when
it matters. Use `field(default_factory=list)` for list or dict defaults.
Use `frozen=True` for values that must not have fields reassigned.

## Example (runnable)
```python
from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class Message:
    role: str
    content: str

    def __post_init__(self) -> None:
        if self.role not in {"system", "user", "assistant"}:
            raise ValueError(f"unknown role: {self.role}")


@dataclass
class Chat:
    messages: list = field(default_factory=list)

    def add(self, role: str, content: str) -> None:
        self.messages.append(Message(role, content))


chat = Chat()
chat.add("user", "Hello")
print([asdict(m) for m in chat.messages])
```

## Exercise
Create a `ModelConfig` dataclass with `model_id`, `temperature` (default 0.2)
and `stop` (a list). Reject a temperature outside 0 to 2 in `__post_init__`.
Show that two instances do not share the same `stop` list.

## Quiz
Q1: What does the dataclass decorator generate? | A) a database table B) __init__, __repr__ and __eq__ C) a network client | answer: B
Q2: How should a list field get its default? | A) field(default_factory=list) B) items: list = [] C) a module-level global | answer: A
Q3: Are type hints enforced at runtime by a dataclass? | A) yes, always B) only for strings C) no, validate yourself | answer: C
Q4: What does frozen=True prevent? | A) reassigning fields B) creating instances C) reading fields | answer: A
Q5: Where can a dataclass validate its values? | A) in __repr__ B) in __post_init__ C) in the import line | answer: B
