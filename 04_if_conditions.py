"""ShadowFox Beginner Task 1 — If conditions."""


CITIES_BY_COUNTRY = {
    "Australia": ["Sydney", "Melbourne", "Brisbane", "Perth"],
    "UAE": ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"],
    "India": ["Mumbai", "Bangalore", "Chennai", "Delhi"],
}


def city_country(city):
    target = city.strip().casefold()
    for country, cities in CITIES_BY_COUNTRY.items():
        if any(target == known_city.casefold() for known_city in cities):
            return country
    return None


def main():
    try:
        height = float(input("Enter height in meters: "))
        weight = float(input("Enter weight in kilograms: "))
        if height <= 0 or weight <= 0:
            print("Height and weight must be positive.")
        else:
            bmi = weight / height**2
            if bmi >= 30:
                category = "Obesity"
            elif bmi >= 25:
                category = "Overweight"
            elif bmi >= 18.5:
                category = "Normal"
            else:
                category = "Underweight"
            print(f"BMI: {bmi:.1f} — {category}")
    except ValueError:
        print("Please enter valid numbers.")

    city = input("Enter a city: ")
    country = city_country(city)
    if country:
        print(f"{city.strip()} is in {country}")
    else:
        print("That city is not in the provided lists.")

    first_city = input("Enter the first city to compare: ")
    second_city = input("Enter the second city to compare: ")
    first_country = city_country(first_city)
    second_country = city_country(second_city)
    if first_country and first_country == second_country:
        print(f"Both cities are in {first_country}")
    else:
        print("They don't belong to the same listed country")


if __name__ == "__main__":
    main()
