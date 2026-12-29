---
id: 08
title: Agent Loops and Tool Calling
objectives: [build a bounded agent loop, validate tool calls]
estimated_min: 20
---
## Concept
An agent is a loop: the model picks an action, your code runs the tool,
the result goes back to the model, until it returns a final answer.

The model only asks for a tool. Your code decides whether to run it. Keep
an allow-list of tools, validate arguments, turn tool errors into messages
the model can read, and cap the number of steps so the loop always ends.

## Example (runnable)
```python
def add(a: int, b: int) -> int:
    return a + b


TOOLS = {"add": add}


def fake_model(history: list) -> dict:
    if not history:
        return {"tool": "add", "args": {"a": 2, "b": 3}}
    return {"final": f"The sum is {history[-1]}"}


def run_agent(model, max_steps: int = 4) -> str:
    history = []
    for _ in range(max_steps):
        action = model(history)
        if "final" in action:
            return action["final"]
        tool = TOOLS.get(action.get("tool"))
        if tool is None:
            history.append("error: unknown tool")
            continue
        try:
            history.append(tool(**action.get("args", {})))
        except (TypeError, ValueError) as exc:
            history.append(f"error: {exc}")
    return "stopped: step limit reached"


print(run_agent(fake_model))
```

## Exercise
Write a fake model that always asks for a tool named `delete_all`. Show that
nothing runs and that the loop stops at the step limit.

## Quiz
Q1: Who actually executes a tool? | A) your program B) the model weights C) the tokenizer | answer: A
Q2: Why set max_steps? | A) to improve spelling B) to guarantee the loop ends C) to skip validation | answer: B
Q3: What should happen for an unknown tool name? | A) run it with eval B) exit without a message C) return an error to the model | answer: C
Q4: What is a tool allow-list? | A) the set of tools the code will run B) a list of users C) the model's vocabulary | answer: A
Q5: What goes back to the model after a tool runs? | A) nothing B) the tool result C) the API key | answer: B
