from unittest.mock import Mock, patch

import pytest

from username_audit.checker import check_username


def test_empty_username_is_rejected():
    with pytest.raises(ValueError):
        check_username("")


@patch("username_audit.checker.requests.get")
def test_public_profile_response(mock_get):
    response = Mock()
    response.status_code = 200
    mock_get.return_value = response

    results = check_username("test_user")

    assert results["github"]["status_code"] == 200
    assert results["github"]["possible_match"] is True


@patch("username_audit.checker.requests.get")
def test_missing_profile_response(mock_get):
    response = Mock()
    response.status_code = 404
    mock_get.return_value = response

    results = check_username("missing_user")

    assert results["github"]["status_code"] == 404
    assert results["github"]["possible_match"] is False
