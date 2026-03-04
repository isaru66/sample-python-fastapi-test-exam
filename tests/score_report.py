"""Pytest plugin that prints a candidate score report after the test session."""

import pytest

# Collect point values from test modules
POINTS_MAP = {}


def pytest_collection_modifyitems(items):
    """Gather point values from test modules after collection."""
    for item in items:
        module = item.module
        points_dict = getattr(module, "POINTS", {})
        for test_name, points in points_dict.items():
            POINTS_MAP[test_name] = points


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """Print score report at the end of the test session."""
    passed = {r.nodeid for r in terminalreporter.stats.get("passed", [])}
    failed = {r.nodeid for r in terminalreporter.stats.get("failed", [])}
    errors = {r.nodeid for r in terminalreporter.stats.get("error", [])}

    all_results = passed | failed | errors

    terminalreporter.write_line("")
    terminalreporter.write_line("=" * 55)
    terminalreporter.write_line("         CANDIDATE SCORE REPORT")
    terminalreporter.write_line("=" * 55)

    total_points = 0
    earned_points = 0

    for test_name, points in sorted(POINTS_MAP.items(), key=lambda x: x[1], reverse=True):
        total_points += points
        # Find the nodeid that ends with this test name
        is_passed = any(test_name in nodeid for nodeid in passed)

        if is_passed:
            earned_points += points
            status = " PASS "
        else:
            status = " FAIL "

        terminalreporter.write_line(
            f"  {status} [{points:>2} pts] {test_name}"
        )

    terminalreporter.write_line("-" * 55)

    if total_points > 0:
        percentage = (earned_points / total_points) * 100
    else:
        percentage = 0

    terminalreporter.write_line(
        f"  Total Score: {earned_points} / {total_points} ({percentage:.0f}%)"
    )
    terminalreporter.write_line("=" * 55)
    terminalreporter.write_line("")
