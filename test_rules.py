from rules import can_create, order_status

# Line format: ((inputs), expected result),  # TC1

# Inputs: people, total_sar
LIMIT_CASES = [
    ((2, 100), True),  # TC1
    ((1, 100), False),  # TC2
    ((6, 100), True),  # TC5
    ((7, 100), False),  # TC6
]

# Inputs: total_sar. One input needs a comma after it, like (50,)
SPECIAL_CASES = [
    ((99,), "on_hold"),  # TC3
    ((100,), "ready"),  # TC4
]


def run(function, cases):
    for inputs, expected in cases:
        actual = function(*inputs)
        result = "PASS" if actual == expected else "FAIL"
        print(result, function.__name__, inputs, "expected:", expected, "actual:", actual)


if __name__ == "__main__":
    run(can_create, LIMIT_CASES)
    run(order_status, SPECIAL_CASES)
