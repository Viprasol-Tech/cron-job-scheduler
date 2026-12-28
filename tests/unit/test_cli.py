"""Tests for the command-line interface."""

from __future__ import annotations

from typer.testing import CliRunner

from cron_job_scheduler.cli import app


def test_next_reports_expression_that_never_runs() -> None:
    # 30 February parses fine but never occurs.
    result = CliRunner().invoke(app, ["next", "0 0 30 2 *", "--after", "2025-01-01 00:00"])
    assert result.exit_code == 1
    assert isinstance(result.exception, SystemExit)  # a clean exit, not a traceback
    assert "no run time found" in result.output
