
"""Unit tests for deadline parsing."""

from datetime import date

import pytest

from routes.tasks import parse_deadline


def test_parse_deadline_valid():
    """Verify a valid deadline."""
    # Arrange
    deadline = "2026-12-20"

    # Act
    result = parse_deadline(deadline)

    # Assert
    assert result == date(2026, 12, 20)


def test_parse_deadline_empty():
    """Verify an empty deadline."""
    # Arrange
    deadline = None

    # Act
    result = parse_deadline(deadline)

    # Assert
    assert result is None


def test_parse_deadline_invalid():
    """Verify an invalid deadline."""
    # Arrange
    deadline = "2026-02-30"

    # Act and Assert
    with pytest.raises(ValueError):
        parse_deadline(deadline)
