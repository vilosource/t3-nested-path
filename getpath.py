def get_path(d: dict, path: list[str], default=None):
    """Get a value from a nested dict using a list of keys as path.

    Args:
        d: The dictionary to traverse.
        path: List of keys representing the path to the desired value.
        default: Value to return if path does not exist or intermediate is not a dict.

    Returns:
        The value at the path, or default if path cannot be traversed.
    """
    if not path:
        return d

    current = d
    for key in path:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current