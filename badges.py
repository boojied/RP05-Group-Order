"""Chooses the badge a party earns for its completed orders."""

BADGES = [
    (1, "First Feast"),
    (3, "Snack Squad"),
    (5, "Legendary Party"),
]


def new_badge(completed_orders):
    """Return the badge earned at exactly this number of orders, or None."""
    for needed, name in BADGES:
        if completed_orders == needed:
            return name
    return None


def earned_badges(completed_orders):
    """Return every badge earned so far."""
    return [name for needed, name in BADGES if completed_orders >= needed]
