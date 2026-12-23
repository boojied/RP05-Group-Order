from rules import can_create, order_status

# Line format: ((inputs), expected result),  # TC1

# Inputs: people, total_sar
LIMIT_CASES = [
]

# Inputs: total_sar. One input needs a comma after it, like (50,)
SPECIAL_CASES = [
]


def run(function, cases):
    for inputs, expected in cases:
        actual = function(*inputs)
        result = "PASS" if actual == expected else "FAIL"
        print(result, function.__name__, inputs, "expected:", expected, "actual:", actual)


if __name__ == "__main__":
    run(can_create, LIMIT_CASES)
    run(order_status, SPECIAL_CASES)
