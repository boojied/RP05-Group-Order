"""Keeps the party members and the money each one added.

A party is a dictionary: {"Sara": 40, "Noura": 35}
"""


def recruit(party, name):
    """Add a member with 0 SAR. Returns False if the name is empty or taken."""
    if name == "" or name in party:
        return False
    party[name] = 0
    return True


def contribute(party, name, amount):
    """Add money for one member. Returns False if the name or amount is wrong."""
    if name not in party or amount <= 0:
        return False
    party[name] += amount
    return True


def leave(party, name):
    """Remove a member and her money. Returns False if she is not in the party."""
    if name not in party:
        return False
    del party[name]
    return True


def total(party):
    """Return all the money in the party."""
    return sum(party.values())


def delivery_share(party, delivery_cost):
    """Return the equal delivery share for each member."""
    if len(party) == 0:
        return 0
    return round(delivery_cost / len(party), 2)
