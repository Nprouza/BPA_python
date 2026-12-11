DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
MAX_CANS = 200
GOAL = 300


def get_cans():

    cans = []

    for day in DAY_NAMES:
        while True:
            try:
                count = int(input(f"{day} cans (0-200): "))
            except ValueError:
                print("Please enter 0 to 200.")
                continue

            if count < 0 or count > MAX_CANS:
                print("Please enter 0 to 200.")
            else:
                cans.append(count)
                break

    return cans


def calculate_total(cans):

    total = 0

    for count in cans:
        total += count

    return total


def find_highest(cans):

    highest = cans[0]

    for count in cans:
        if count > highest:
            highest = count

    return highest


def find_day(cans, value):

    for index in range(len(cans)):
        if cans[index] == value:
            return DAY_NAMES[index]

    return ""


def main():
    print("Welcome to the Food Drive Tracker!")

    # Input
    cans = get_cans()

    # Processing
    total = calculate_total(cans)
    highest = find_highest(cans)
    best_day = find_day(cans, highest)
    average = total / len(DAY_NAMES)

    # Output
    print("=" * 20)
    print("Food Drive Report")
    print("=" * 20)

    for index in range (len(DAY_NAMES)):
        print(f"{DAY_NAMES[index]:<10}{cans[index]:>5}")

    print("-" * 20)
    print(f"Total cans: {total}")
    print(f"Average per day: {average:.2f}")
    print(f"Best day: {best_day}({highest})")

    if total >= GOAL:
        print("Goal met! Great Job!")
    else:
        print(f"{GOAL - total} cans short of the goal.")


if __name__ == "__main__":
    main()


