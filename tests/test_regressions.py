import os
import time
from types import SimpleNamespace

import pytest
from smolagents import AgentMaxStepsError

import config
import progress
import tutor
from tools import run_python


def test_all_eleven_lessons_exist() -> None:
    assert [slug[:2] for slug in progress.slugs()] == [f"{n:02d}" for n in range(1, 12)]


def test_long_output_keeps_exit_code() -> None:
    out = run_python("print('x' * 10000)")
    assert len(out) <= 4000
    assert out.endswith("exit code: 0")


def test_non_utf8_output_does_not_crash() -> None:
    out = run_python("import sys\nsys.stdout.buffer.write(b'\\xff')")
    assert "exit code: 0" in out


def test_timeout_kills_grandchildren(monkeypatch) -> None:
    monkeypatch.setattr(config, "RUN_TIMEOUT", 2)
    code = (
        "import subprocess, sys, time\n"
        "child = 'import time; time.sleep(4); open(\\'late.txt\\', \\'w\\').close()'\n"
        "subprocess.Popen([sys.executable, '-c', child])\n"
        "time.sleep(30)\n"
    )
    assert run_python(code) == "Timed out after 2s"
    time.sleep(4)
    assert not (config.SANDBOX_DIR / "late.txt").exists()


@pytest.mark.parametrize("payload", ['{"completed": [], "quizzes": [1]}', '{"completed": [1], "quizzes": []}'])
def test_bad_progress_entries_recover(payload) -> None:
    config.PROGRESS_PATH.write_text(payload, encoding="utf-8")
    assert "Completed 0/11" in progress.summary()


def test_summary_ignores_removed_lessons() -> None:
    config.PROGRESS_PATH.write_text('{"completed": ["gone"], "quizzes": []}', encoding="utf-8")
    assert "Completed 0/11" in progress.summary()


def test_step_limit_is_reported() -> None:
    step = SimpleNamespace(tool_calls=None, error=AgentMaxStepsError.__new__(AgentMaxStepsError))

    class Agent:
        memory = SimpleNamespace(steps=[])

        def run(self, task, reset=True):
            self.memory.steps.append(step)
            return "partial"

    output = []
    tutor.TutorApp(output_fn=output.append)._run_agent("task", Agent())
    assert any("step limit" in line for line in output)


def test_ctrl_c_cancels_command_only() -> None:
    lines = iter(["/run", KeyboardInterrupt, "/quit"])

    def fake_input(prompt=""):
        item = next(lines)
        if item is KeyboardInterrupt:
            raise KeyboardInterrupt
        return item

    output = []
    tutor.TutorApp(input_fn=fake_input, output_fn=output.append).run()
    assert any("Cancelled" in line for line in output)
    assert any("Bye" in line for line in output)
