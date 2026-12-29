---
id: 05
title: Logging for LLM Applications
objectives: [use named loggers and levels, keep secrets and prompts out of logs]
estimated_min: 15
---
## Concept
`print` is for the user; `logging` is for the developer. Each module gets
its own logger with `logging.getLogger(__name__)`. Levels (DEBUG, INFO,
WARNING, ERROR) let you choose how much to see without editing code.

Configure handlers once, at the program's entry point, not inside library
modules. Log facts that help debugging: model ID, latency, token counts,
error type. Do not log API keys or full prompts. Use `log.exception`
inside an `except` block to keep the traceback.

## Example (runnable)
```python
import logging
import sys
import time

logging.basicConfig(
    stream=sys.stdout,
    level=logging.INFO,
    format="%(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("llm_client")


def fake_call(prompt: str) -> str:
    started = time.perf_counter()
    reply = "ok"
    log.info("call done chars=%d ms=%.1f", len(prompt), (time.perf_counter() - started) * 1000)
    return reply


fake_call("a private prompt")
log.debug("hidden at INFO level")
try:
    1 / 0
except ZeroDivisionError:
    log.exception("call failed")
```

## Exercise
Write `setup_logging(path)` that logs to a `RotatingFileHandler` and sends
only warnings to stderr. Calling it twice must not add duplicate handlers.

## Quiz
Q1: Which call gets a module's own logger? | A) logging.getLogger(__name__) B) logging.print() C) logging.new(__file__) | answer: A
Q2: Which should never be logged? | A) latency B) an API key C) the model ID | answer: B
Q3: Where should handlers be configured? | A) in every function B) inside each library module C) once at the entry point | answer: C
Q4: What does log.exception add? | A) the traceback B) a retry C) a new log file | answer: A
Q5: With level INFO, what happens to DEBUG messages? | A) they crash the program B) they are not shown C) they become errors | answer: B
