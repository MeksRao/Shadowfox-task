"""ShadowFox Beginner Task 1 — List operations."""


def main():
    justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
    print("Starting list:", justice_league)
    print("Member count:", len(justice_league))

    justice_league.extend(["Batgirl", "Nightwing"])
    print("After recruiting Batgirl and Nightwing:", justice_league)

    justice_league.remove("Wonder Woman")
    justice_league.insert(0, "Wonder Woman")
    print("With Wonder Woman as leader:", justice_league)

    # Move Green Lantern between the initially adjacent Flash and Aquaman.
    justice_league.remove("Green Lantern")
    flash_index = justice_league.index("Flash")
    justice_league.insert(flash_index + 1, "Green Lantern")
    print("With Green Lantern between Flash and Aquaman:", justice_league)

    justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
    print("Replacement team:", justice_league)

    justice_league.sort()
    print("Sorted team:", justice_league)
    print("New leader:", justice_league[0])


if __name__ == "__main__":
    main()
