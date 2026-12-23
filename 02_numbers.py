"""ShadowFox Beginner Task 1 — Numbers."""


def format_number(number, representation):
    return format(number, representation)


def main():
    print(f"format(145, 'o') = {format_number(145, 'o')} (octal)")

    radius_m = 84
    area_m2 = 3.14 * radius_m**2
    water_liters = area_m2 * 1.4
    print(f"Pond area: {area_m2:.2f} square meters")
    print(f"Water in pond: {int(water_liters)} liters")

    distance_m = 490
    time_seconds = 7 * 60
    speed_mps = distance_m / time_seconds
    print(f"Speed without decimals: {int(speed_mps)} meters per second")


if __name__ == "__main__":
    main()
