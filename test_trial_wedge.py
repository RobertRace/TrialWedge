"""Tests for the trial wedge application."""

import pytest

from trial_wedge import print_inverted_wedge, print_wedge


class TestPrintWedge:
    """Tests for the print_wedge function."""

    def test_wedge_height_1(self) -> None:
        """Test wedge with height 1."""
        result = print_wedge(1)
        assert result == "*"

    def test_wedge_height_3(self) -> None:
        """Test wedge with height 3."""
        expected = "  *\n ***\n*****"
        result = print_wedge(3)
        assert result == expected

    def test_wedge_height_5(self) -> None:
        """Test wedge with height 5."""
        lines = print_wedge(5).split("\n")
        assert len(lines) == 5
        assert lines[0].strip() == "*"
        assert lines[4].strip() == "*********"

    def test_wedge_invalid_height(self) -> None:
        """Test that invalid height raises ValueError."""
        with pytest.raises(ValueError, match="Height must be at least 1"):
            print_wedge(0)

        with pytest.raises(ValueError, match="Height must be at least 1"):
            print_wedge(-1)


class TestPrintInvertedWedge:
    """Tests for the print_inverted_wedge function."""

    def test_inverted_wedge_height_1(self) -> None:
        """Test inverted wedge with height 1."""
        result = print_inverted_wedge(1)
        assert result == "*"

    def test_inverted_wedge_height_3(self) -> None:
        """Test inverted wedge with height 3."""
        expected = "*****\n ***\n  *"
        result = print_inverted_wedge(3)
        assert result == expected

    def test_inverted_wedge_height_5(self) -> None:
        """Test inverted wedge with height 5."""
        lines = print_inverted_wedge(5).split("\n")
        assert len(lines) == 5
        assert lines[0].strip() == "*********"
        assert lines[4].strip() == "*"

    def test_inverted_wedge_invalid_height(self) -> None:
        """Test that invalid height raises ValueError."""
        with pytest.raises(ValueError, match="Height must be at least 1"):
            print_inverted_wedge(0)

        with pytest.raises(ValueError, match="Height must be at least 1"):
            print_inverted_wedge(-1)
