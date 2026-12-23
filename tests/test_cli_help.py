"""Test command-line help text."""

import pytest

from pipeline_init.cli import main


def test_bump_help_shows_a_single_path(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["bump", "--help"])

    assert excinfo.value.code == 0
    output = capsys.readouterr().out
    assert "usage: pipeline-init bump [-h] [--apply] [--ruleset RULESET] PATH" in output
    assert "PATH [PATH ...]" not in output
