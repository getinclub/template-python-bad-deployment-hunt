from incident import check_deployment


def find_bad_deployment(total_deployments: int = 500) -> int:
    """
    Find the first bad deployment commit ID.
    Must use Binary Search to minimize API calls.
    """
    left = 1
    right = total_deployments

    # TODO: Implement Binary Search
    # HINT: If check_deployment(mid) is True, the bad commit is at mid or earlier.
    # HINT: If check_deployment(mid) is False, the bad commit is strictly after mid.

    pass  # Replace with your logic
