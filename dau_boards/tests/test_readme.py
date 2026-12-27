"""The README's Python blocks run, and each prints the text block after it."""

import contextlib
import io
import re
from pathlib import Path

import pytest

README = Path(__file__).parents[2] / "README.md"
BLOCK = re.compile(r"```python\n(.*?)```\n+```text\n(.*?)```", re.DOTALL)


@pytest.mark.skipif(not README.exists(), reason="the README is not part of an installed package")
def test_the_readme_examples_print_what_they_show() -> None:
    blocks = BLOCK.findall(README.read_text())
    assert blocks
    for source, shown in blocks:
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            exec(source, {})  # noqa: S102 (the README's own example)
        assert printed.getvalue() == shown
