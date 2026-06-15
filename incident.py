import random

# The bad commit is randomly chosen between 1 and 500 for each run
_BAD_COMMIT = random.randint(1, 500)
_API_CALL_COUNT = 0


def check_deployment(commit_id: int) -> bool:
    """
    Queries the internal monitoring system.
    Returns True if the deployment is BAD (has latency).
    Returns False if the deployment is GOOD.
    """
    global _API_CALL_COUNT
    _API_CALL_COUNT += 1

    # If the commit_id is >= the bad commit, it has the bug
    return commit_id >= _BAD_COMMIT


def get_api_call_count() -> int:
    return _API_CALL_COUNT


def get_actual_bad_commit() -> int:
    return _BAD_COMMIT
