"""Tests for the starter skill.

Replace these with real tests for your skill implementation.
"""

from skill_starter import healthcheck


def test_healthcheck():
    """Verify the skill module loads and the healthcheck passes."""
    assert healthcheck() is True
