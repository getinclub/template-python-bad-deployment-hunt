import math

import pytest

import incident
from solver import find_bad_deployment

API_CALL_LIMIT = 20
TOTAL_DEPLOYMENTS = 500


def reset_incident(bad_commit: int) -> None:
    incident._BAD_COMMIT = bad_commit
    incident._API_CALL_COUNT = 0


@pytest.mark.parametrize("bad_commit", [1, 250, 500, 342, 17, 499])
def test_finds_correct_bad_commit(bad_commit: int):
    reset_incident(bad_commit)
    result = find_bad_deployment(TOTAL_DEPLOYMENTS)
    assert result == bad_commit


@pytest.mark.parametrize("bad_commit", [1, 100, 342, 500])
def test_stays_within_api_call_limit(bad_commit: int):
    reset_incident(bad_commit)
    find_bad_deployment(TOTAL_DEPLOYMENTS)
    assert incident.get_api_call_count() <= API_CALL_LIMIT


def test_uses_logarithmic_number_of_calls():
    reset_incident(342)
    find_bad_deployment(TOTAL_DEPLOYMENTS)
    max_expected = math.ceil(math.log2(TOTAL_DEPLOYMENTS)) + 1
    assert incident.get_api_call_count() <= max_expected


def test_first_bad_not_later_than_actual():
    """Anti-cheat: returned commit must be bad; commit before it must be good."""
    bad_commit = 200
    reset_incident(bad_commit)
    result = find_bad_deployment(TOTAL_DEPLOYMENTS)

    assert result == bad_commit
    reset_incident(bad_commit)
    assert incident.check_deployment(result) is True
    if result > 1:
        reset_incident(bad_commit)
        assert incident.check_deployment(result - 1) is False
