"""ShadowFox Beginner Task 1 — For loops."""

import random


def main():
    rolls = []
    for _ in range(20):
        rolls.append(random.randint(1, 6))

    consecutive_sixes = 0
    for index in range(1, len(rolls)):
        if rolls[index - 1] == 6 and rolls[index] == 6:
            consecutive_sixes += 1

    print("20 die rolls:", rolls)
    print("Number of sixes:", rolls.count(6))
    print("Number of ones:", rolls.count(1))
    print("Adjacent pairs of sixes:", consecutive_sixes)

    completed = 0
    for _ in range(10):
        completed += 10
        print(f"You completed {completed} jumping jacks.")
        if completed == 100:
            print("Congratulations! You completed the workout.")
            break

        tired = input("Are you tired? (yes/no): ").strip().casefold()
        if tired in {"yes", "y"}:
            skip = input("Skip the remaining sets? (yes/no): ").strip().casefold()
            if skip in {"yes", "y"}:
                print(f"You completed a total of {completed} jumping jacks.")
                break
        print(f"{100 - completed} jumping jacks remaining.")


if __name__ == "__main__":
    main()
