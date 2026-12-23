"""Food Quest: turn a group order into an RPG. Run: python quest.py"""

from badges import earned_badges, new_badge
from party import contribute, delivery_share, leave, recruit, total
from rules import can_create, order_status

GOAL_SAR = 100
DELIVERY_SAR = 20

MENU = """
1. Recruit a party member
2. Add a contribution
3. Remove a member
4. Complete the order
5. Quit"""


def has_space(party):
    """The first member can always join. After that, rules.py decides."""
    return len(party) == 0 or can_create(len(party) + 1, GOAL_SAR)


def progress_bar(amount):
    filled = int(min(amount / GOAL_SAR, 1) * 20)
    return "[" + "#" * filled + "-" * (20 - filled) + "]"


def show(party, completed):
    amount = total(party)
    print("\n=== FOOD QUEST ===")
    for name, sar in party.items():
        print(f"  {name}: {sar} SAR")
    print(f"Party: {len(party)} of 6")
    print(f"Gold:  {progress_bar(amount)} {amount} / {GOAL_SAR} SAR")
    print(f"Order: {order_status(amount)}")
    if party:
        print(f"Delivery: {delivery_share(party, DELIVERY_SAR)} SAR each")
    print("Badges:", ", ".join(earned_badges(completed)) or "none yet")


def ask_amount():
    """Return a whole number of SAR, or 0 if the text is not a number."""
    text = input("Amount in SAR: ").strip()
    return int(text) if text.isdecimal() else 0


def play():
    party = {}
    completed = 0

    while True:
        show(party, completed)
        print(MENU)
        choice = input("Choose 1-5: ").strip()
        was_ready = order_status(total(party)) == "ready"

        if choice == "1":
            if not has_space(party):
                print("Party is full")
            elif recruit(party, input("Name: ").strip()):
                print("A new member joined the party!")
            else:
                print("That name is empty or already in the party")

        elif choice == "2":
            name = input("Name: ").strip()
            if not contribute(party, name, ask_amount()):
                print("Check the name and the amount")
            elif not was_ready and order_status(total(party)) == "ready":
                print(f"ACHIEVEMENT UNLOCKED: {GOAL_SAR} SAR!")

        elif choice == "3":
            if not leave(party, input("Name: ").strip()):
                print("That name is not in the party")
            elif was_ready and order_status(total(party)) == "on_hold":
                print("The total dropped. The order is on hold")

        elif choice == "4":
            amount = total(party)
            if can_create(len(party), amount) and order_status(amount) == "ready":
                completed += 1
                party = {}
                print("QUEST COMPLETE! Your order is on its way")
                if new_badge(completed):
                    print("NEW BADGE:", new_badge(completed))
            else:
                print(f"Not yet: you need 2 to 6 members and {GOAL_SAR} SAR")

        elif choice == "5":
            print("Goodbye, hero!")
            return

        else:
            print("Choose a number from 1 to 5")


if __name__ == "__main__":
    play()
