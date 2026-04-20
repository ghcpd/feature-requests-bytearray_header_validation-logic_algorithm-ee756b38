"""Regression test for header validation with trailing newline characters.

Ensures that header values ending with newline characters are properly
rejected by the header validation logic, preventing potential HTTP header
injection attacks.
"""

import pytest

from requests.exceptions import InvalidHeader
from requests.utils import check_header_validity


class TestHeaderNewlineValidation:
    """Verify that trailing newline characters in header values are rejected."""

    def test_header_value_with_trailing_newline_is_rejected(self):
        """A header value ending with \\n must raise InvalidHeader."""
        with pytest.raises(InvalidHeader):
            check_header_validity(("X-Custom-Header", "value\n"))

    def test_header_value_with_lone_newline_is_rejected(self):
        """A header value that is just \\n must raise InvalidHeader."""
        with pytest.raises(InvalidHeader):
            check_header_validity(("X-Custom-Header", "\n"))

    def test_header_name_with_trailing_newline_is_rejected(self):
        """A header name ending with \\n must raise InvalidHeader."""
        with pytest.raises(InvalidHeader):
            check_header_validity(("X-Bad-Name\n", "value"))

    def test_valid_header_still_passes(self):
        """Normal headers without newlines should still pass validation."""
        # Should not raise
        check_header_validity(("X-Good-Header", "good-value"))

    def test_empty_header_value_still_passes(self):
        """Empty header values should still pass validation."""
        # Should not raise
        check_header_validity(("X-Good-Header", ""))
