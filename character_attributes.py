"""Calculate character attributes from point contributions."""


def total_attributes(*sources: dict[str, int]) -> dict[str, int]:
    """Sum integer points by attribute. Omitted attributes contribute zero."""
    totals = {}
    for source in sources:
        if not isinstance(source, dict):
            raise TypeError("Each source must be a dictionary")
        for name, points in source.items():
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Attribute names must be nonblank strings")
            if type(points) is not int:  # Booleans are not point values.
                raise TypeError("Attribute points must be integers")
            totals[name] = totals.get(name, 0) + points
    return totals
