def can_create(people, total_sar):
    if people < 2 or people > 6:
        return False

    if total_sar < 100:
        return False

    return True


def order_status(total_sar):
    if total_sar <= 100:
        return "on_hold"

    return "ready"
