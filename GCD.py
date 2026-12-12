def gcd_brute(a, b):
    steps = 0
    for i in range(min(a, b), 0, -1):
        steps += 1
        if a % i == 0 and b % i == 0:
            return i, steps
    return max(a, b), steps


def gcd_euclid(a, b):
    steps = 0
    while b:
        a, b = b, a % b
        steps += 1
    return a, steps


def compare(a, b):
    g, e_steps = gcd_euclid(a, b)
    g_brute, b_steps = gcd_brute(a, b)
    print(f"gcd({a}, {b}) = {g} | Euclid: {e_steps} steps | Brute: {b_steps} steps")


for a, b in [(16, 24), (24, 16), (12, 8), (1071, 462), (0, 5), (832040, 514229)]:
    compare(a, b)

while True:
    text = input("\nEnter two numbers (or press Enter to quit): ")
    parts = text.split()
    if not parts:
        break
    try:
        a, b = int(parts[0]), int(parts[1])
        if len(parts) != 2 or a < 0 or b < 0 or a == b == 0:
            print("Invalid input. Enter two non-negative integers (not both 0).")
        else:
            compare(a, b)
    except (ValueError, IndexError):
        print("Invalid input. Enter two whole numbers.")
